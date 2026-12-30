# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a408cefe3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a408cefe3(state, local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3, local_t2p_l793_344a959441_4, local_t2p_l794_27b0d47a26_5, local_t2p_l795_04ea3e215e_6, local_t2p_l796_5bc983b448_7, local_t2p_l797_4bfa0013d6_8, local_t2p_l798_4cfe301086_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a408cefe3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a408cefe3, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a408cefe3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a408cefe3 = True
    with state._heap.frame(state, (local_t2p_l789_b9b5eeef75_0, local_t2p_l790_c854a6275b_1, local_t2p_l791_77a3dcc44d_2, local_t2p_l792_e80decd9ae_3, local_t2p_l793_344a959441_4, local_t2p_l794_27b0d47a26_5, local_t2p_l795_04ea3e215e_6, local_t2p_l796_5bc983b448_7, local_t2p_l797_4bfa0013d6_8, local_t2p_l798_4cfe301086_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_11 = local_t2p_l792_e80decd9ae_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("issues")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("length")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell("propertyKeyTypes")
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l799_63244c57b8_25 = value_25
                                _roots.scopes[-1].append(local_t2p_l799_63244c57b8_25)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l799_63244c57b8_25
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = "has"
                                value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l800_01416cdfca_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l800_01416cdfca_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l799_63244c57b8_25
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l800_01416cdfca_32
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                                _stmt_stack[-1].append(value_38)
                                local_t2p_l801_04995216b3_38 = value_38
                                _roots.scopes[-1].append(local_t2p_l801_04995216b3_38)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_40 = local_t2p_l801_04995216b3_38
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l799_63244c57b8_25
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l800_01416cdfca_32
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l795_04ea3e215e_6.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_47)
                                    value_49 = value_48
                                    value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _roots.keep(_Vector([value_51], 1))
                                    local_t2p_l802_ff0ab0d4d6_52 = _roots.bind(_Cell(value_52))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = _roots.keep(local_t2p_l802_ff0ab0d4d6_52)
                                value_55 = value_54
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = value_57
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                        if value_60:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_61 = local_t2p_l794_27b0d47a26_5.get()
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _Cell(value_61)
                                        _stmt_stack[-1].append(value_62)
                                        value_63 = _Cell("issues")
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                                        _stmt_stack[-1].append(value_64)
                                        local_t2p_l803_d977491218_64 = value_64
                                        _roots.scopes[-1].append(local_t2p_l803_d977491218_64)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = local_t2p_l803_d977491218_64
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = "push"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_67, value_70)
                                        _stmt_stack[-1].append(value_71)
                                        local_t2p_l804_35ac0914a3_71 = value_71
                                        _roots.scopes[-1].append(local_t2p_l804_35ac0914a3_71)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_73 = local_t2p_l803_d977491218_64
                                        value_74 = _Cell(value_73)
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = local_t2p_l804_35ac0914a3_71
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_74, value_76)
                                        _stmt_stack[-1].append(value_77)
                                        local_t2p_l805_7b21692dbc_77 = value_77
                                        _roots.scopes[-1].append(local_t2p_l805_7b21692dbc_77)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_79 = local_t2p_l805_7b21692dbc_77
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = local_t2p_l803_d977491218_64
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = local_t2p_l804_35ac0914a3_71
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_85 = _Vector([], 0)
                                            local_t2p_l806_16615175a1_85 = _roots.bind(_Cell(value_85))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_87 = _roots.keep(local_t2p_l806_16615175a1_85)
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            def value_89():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_90 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        local_t2p_l807_11a7516021_92 = value_92
                                                        _roots.scopes[-1].append(local_t2p_l807_11a7516021_92)
                                                    with _roots.heap.statement_context:
                                                        value_94 = local_t2p_l807_11a7516021_92
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = "prefixIssues"
                                                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_95, value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        local_t2p_l808_fcfd6368a8_99 = value_99
                                                        _roots.scopes[-1].append(local_t2p_l808_fcfd6368a8_99)
                                                    with _roots.heap.statement_context:
                                                        value_101 = local_t2p_l807_11a7516021_92
                                                        value_102 = _Cell(value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = local_t2p_l808_fcfd6368a8_99
                                                        value_104 = _Cell(value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_102, value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        local_t2p_l809_89e6ac0d34_105 = value_105
                                                        _roots.scopes[-1].append(local_t2p_l809_89e6ac0d34_105)
                                                    value_107 = local_t2p_l809_89e6ac0d34_105
                                                    value_108 = _Cell(value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = local_t2p_l807_11a7516021_92
                                                    value_110 = _Cell(value_109)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = local_t2p_l808_fcfd6368a8_99
                                                    value_112 = _Cell(value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_113 = local_t2p_l795_04ea3e215e_6.get()
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = _Cell(value_113)
                                                            _stmt_stack[-1].append(value_114)
                                                            value_115 = local_t2p_l792_e80decd9ae_3.get()
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = _Cell(value_115)
                                                            _stmt_stack[-1].append(value_116)
                                                            value_117 = _Cell("issues")
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                                                            _stmt_stack[-1].append(value_118)
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            value_120 = _roots.keep(_Vector([value_114, value_119], 2))
                                                            local_t2p_l810_81e3dd0f30_120 = _roots.bind(_Cell(value_120))
                                                        value_122 = _roots.keep(local_t2p_l810_81e3dd0f30_120)
                                                        value_123 = value_122
                                                    value_124 = _Cell(value_123)
                                                    _stmt_stack[-1].append(value_124)
                                                    value_125 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_108, value_110, value_112, value_124)
                                                    _stmt_stack[-1].append(value_125)
                                                    value_126 = value_125
                                                return value_126
                                            value_127 = _roots.keep(value_89())
                                            value_128 = _Cell(value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_88, value_128)
                                        value_130 = _roots.keep(local_t2p_l806_16615175a1_85)
                                        value_131 = value_130
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_80, value_82, value_84, value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = value_133
                        else:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_135 = local_t2p_l794_27b0d47a26_5.get()
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell("issues")
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                                        _stmt_stack[-1].append(value_138)
                                        local_t2p_l811_dbc73851c1_138 = value_138
                                        _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_138)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_140 = local_t2p_l811_dbc73851c1_138
                                        value_141 = _Cell(value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = "push"
                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_141, value_144)
                                        _stmt_stack[-1].append(value_145)
                                        local_t2p_l812_8be75d12a9_145 = value_145
                                        _roots.scopes[-1].append(local_t2p_l812_8be75d12a9_145)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_147 = local_t2p_l811_dbc73851c1_138
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = local_t2p_l812_8be75d12a9_145
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_148, value_150)
                                        _stmt_stack[-1].append(value_151)
                                        local_t2p_l813_c80be2be52_151 = value_151
                                        _roots.scopes[-1].append(local_t2p_l813_c80be2be52_151)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_153 = local_t2p_l813_c80be2be52_151
                                    value_154 = _Cell(value_153)
                                    _stmt_stack[-1].append(value_154)
                                    value_155 = local_t2p_l811_dbc73851c1_138
                                    value_156 = _Cell(value_155)
                                    _stmt_stack[-1].append(value_156)
                                    value_157 = local_t2p_l812_8be75d12a9_145
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_159():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_160 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_160)
                                                        local_t2p_l814_96e50a172b_160 = value_160
                                                        _roots.scopes[-1].append(local_t2p_l814_96e50a172b_160)
                                                    with _roots.heap.statement_context:
                                                        value_162 = local_t2p_l814_96e50a172b_160
                                                        value_163 = _Cell(value_162)
                                                        _stmt_stack[-1].append(value_163)
                                                        value_164 = _Cell("code")
                                                        _stmt_stack[-1].append(value_164)
                                                        value_165 = "invalid_key"
                                                        value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = _Cell(value_166)
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_163, value_164, value_167)
                                                    with _roots.heap.statement_context:
                                                        value_169 = local_t2p_l814_96e50a172b_160
                                                        value_170 = _Cell(value_169)
                                                        _stmt_stack[-1].append(value_170)
                                                        value_171 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_171)
                                                        value_172 = "map"
                                                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _Cell(value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_170, value_171, value_174)
                                                    with _roots.heap.statement_context:
                                                        value_176 = local_t2p_l814_96e50a172b_160
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell("input")
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = local_t2p_l796_5bc983b448_7.get()
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_177, value_178, value_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l814_96e50a172b_160
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell("inst")
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = local_t2p_l797_4bfa0013d6_8.get()
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_183, value_184, value_186)
                                                    with _roots.heap.statement_context:
                                                        value_188 = local_t2p_l814_96e50a172b_160
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = _Cell("issues")
                                                        _stmt_stack[-1].append(value_190)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_191 = local_t2p_l792_e80decd9ae_3.get()
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = _Cell(value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_192, value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                local_t2p_l815_2b5c5f8886_194 = value_194
                                                                _roots.scopes[-1].append(local_t2p_l815_2b5c5f8886_194)
                                                            with _roots.heap.statement_context:
                                                                value_196 = local_t2p_l815_2b5c5f8886_194
                                                                value_197 = _Cell(value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = "map"
                                                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell(value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_197, value_200)
                                                                _stmt_stack[-1].append(value_201)
                                                                local_t2p_l816_7a38bb7514_201 = value_201
                                                                _roots.scopes[-1].append(local_t2p_l816_7a38bb7514_201)
                                                            with _roots.heap.statement_context:
                                                                value_203 = local_t2p_l815_2b5c5f8886_194
                                                                value_204 = _Cell(value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = local_t2p_l816_7a38bb7514_201
                                                                value_206 = _Cell(value_205)
                                                                _stmt_stack[-1].append(value_206)
                                                                value_207 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_204, value_206)
                                                                _stmt_stack[-1].append(value_207)
                                                                local_t2p_l817_3c945fe32a_207 = value_207
                                                                _roots.scopes[-1].append(local_t2p_l817_3c945fe32a_207)
                                                            value_209 = local_t2p_l817_3c945fe32a_207
                                                            value_210 = _Cell(value_209)
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = local_t2p_l815_2b5c5f8886_194
                                                            value_212 = _Cell(value_211)
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = local_t2p_l816_7a38bb7514_201
                                                            value_214 = _Cell(value_213)
                                                            _stmt_stack[-1].append(value_214)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_215 = _Cell("")
                                                                    _stmt_stack[-1].append(value_215)
                                                                    value_216 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_216)
                                                                    value_217 = _Cell("(iss) => util.finalizeIssue(iss, ctx, core.config())")
                                                                    _stmt_stack[-1].append(value_217)
                                                                    value_218 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_218)
                                                                    value_219 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = local_t2p_l798_4cfe301086_9.get()
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = _Cell(value_220)
                                                                    _stmt_stack[-1].append(value_221)
                                                                    def value_222(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_1909669df2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_223 = capture0.get()
                                                                            value_224 = _storage._copy_e18b50ad06c684(value_223, True)
                                                                            value_225 = _Cell(value_224)
                                                                            return value_222(value_225)
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1909669df2, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1909669df2), (state, capture0,))
                                                                    value_226 = _roots.keep(value_222(value_221))
                                                                    value_227 = _Cell(value_226)
                                                                    _stmt_stack[-1].append(value_227)
                                                                    value_228 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_215, value_216, value_217, value_218, value_219, value_227)
                                                                    _stmt_stack[-1].append(value_228)
                                                                    value_229 = _Cell(value_228)
                                                                    _stmt_stack[-1].append(value_229)
                                                                    value_230 = _roots.keep(_Vector([value_229], 1))
                                                                    local_t2p_l818_9c61db4393_230 = _roots.bind(_Cell(value_230))
                                                                value_232 = _roots.keep(local_t2p_l818_9c61db4393_230)
                                                                value_233 = value_232
                                                            value_234 = _Cell(value_233)
                                                            _stmt_stack[-1].append(value_234)
                                                            value_235 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_210, value_212, value_214, value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = value_235
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_189, value_190, value_237)
                                                    value_239 = local_t2p_l814_96e50a172b_160
                                                    value_240 = value_239
                                                return value_240
                                            value_241 = _roots.keep(value_159())
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _roots.keep(_Vector([value_242], 1))
                                            local_t2p_l819_ac1b72ef0e_243 = _roots.bind(_Cell(value_243))
                                        value_245 = _roots.keep(local_t2p_l819_ac1b72ef0e_243)
                                        value_246 = value_245
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_154, value_156, value_158, value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = value_248
                else:
                    pass
            with _roots.heap.statement_context:
                value_250 = local_t2p_l793_344a959441_4.get()
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = _Cell("issues")
                _stmt_stack[-1].append(value_252)
                value_253 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_251, value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell("length")
                _stmt_stack[-1].append(value_255)
                value_256 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_254, value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_257)
                if value_258:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_259 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_259)
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                value_261 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_260)
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell(value_261)
                                _stmt_stack[-1].append(value_262)
                                value_263 = _Cell("propertyKeyTypes")
                                _stmt_stack[-1].append(value_263)
                                value_264 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_262, value_263)
                                _stmt_stack[-1].append(value_264)
                                local_t2p_l820_155c17c366_264 = value_264
                                _roots.scopes[-1].append(local_t2p_l820_155c17c366_264)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_266 = local_t2p_l820_155c17c366_264
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = "has"
                                value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_267, value_270)
                                _stmt_stack[-1].append(value_271)
                                local_t2p_l821_1fd1a58e33_271 = value_271
                                _roots.scopes[-1].append(local_t2p_l821_1fd1a58e33_271)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_273 = local_t2p_l820_155c17c366_264
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = local_t2p_l821_1fd1a58e33_271
                                value_276 = _Cell(value_275)
                                _stmt_stack[-1].append(value_276)
                                value_277 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_274, value_276)
                                _stmt_stack[-1].append(value_277)
                                local_t2p_l822_2e65f76d5d_277 = value_277
                                _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_277)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_279 = local_t2p_l822_2e65f76d5d_277
                            value_280 = _Cell(value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = local_t2p_l820_155c17c366_264
                            value_282 = _Cell(value_281)
                            _stmt_stack[-1].append(value_282)
                            value_283 = local_t2p_l821_1fd1a58e33_271
                            value_284 = _Cell(value_283)
                            _stmt_stack[-1].append(value_284)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_285 = local_t2p_l795_04ea3e215e_6.get()
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = _Cell(value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_286)
                                    value_288 = value_287
                                    value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell(value_289)
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = _roots.keep(_Vector([value_290], 1))
                                    local_t2p_l823_f61a35aebc_291 = _roots.bind(_Cell(value_291))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_293 = _roots.keep(local_t2p_l823_f61a35aebc_291)
                                value_294 = value_293
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_280, value_282, value_284, value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = value_296
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_298)
                        if value_299:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_300 = local_t2p_l794_27b0d47a26_5.get()
                                        _stmt_stack[-1].append(value_300)
                                        value_301 = _Cell(value_300)
                                        _stmt_stack[-1].append(value_301)
                                        value_302 = _Cell("issues")
                                        _stmt_stack[-1].append(value_302)
                                        value_303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_301, value_302)
                                        _stmt_stack[-1].append(value_303)
                                        local_t2p_l824_24222d541b_303 = value_303
                                        _roots.scopes[-1].append(local_t2p_l824_24222d541b_303)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_305 = local_t2p_l824_24222d541b_303
                                        value_306 = _Cell(value_305)
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = "push"
                                        value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_307,))
                                        _stmt_stack[-1].append(value_308)
                                        value_309 = _Cell(value_308)
                                        _stmt_stack[-1].append(value_309)
                                        value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_306, value_309)
                                        _stmt_stack[-1].append(value_310)
                                        local_t2p_l825_ee2860b1a6_310 = value_310
                                        _roots.scopes[-1].append(local_t2p_l825_ee2860b1a6_310)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_312 = local_t2p_l824_24222d541b_303
                                        value_313 = _Cell(value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = local_t2p_l825_ee2860b1a6_310
                                        value_315 = _Cell(value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_313, value_315)
                                        _stmt_stack[-1].append(value_316)
                                        local_t2p_l826_eb84f48600_316 = value_316
                                        _roots.scopes[-1].append(local_t2p_l826_eb84f48600_316)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_318 = local_t2p_l826_eb84f48600_316
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = local_t2p_l824_24222d541b_303
                                    value_321 = _Cell(value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = local_t2p_l825_ee2860b1a6_310
                                    value_323 = _Cell(value_322)
                                    _stmt_stack[-1].append(value_323)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_324 = _Vector([], 0)
                                            local_t2p_l827_cb9fe9de61_324 = _roots.bind(_Cell(value_324))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_326 = _roots.keep(local_t2p_l827_cb9fe9de61_324)
                                            value_327 = _Cell(value_326)
                                            _stmt_stack[-1].append(value_327)
                                            def value_328():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_329 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = _Cell(value_329)
                                                        _stmt_stack[-1].append(value_330)
                                                        value_331 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_330)
                                                        _stmt_stack[-1].append(value_331)
                                                        local_t2p_l828_23cbb029ff_331 = value_331
                                                        _roots.scopes[-1].append(local_t2p_l828_23cbb029ff_331)
                                                    with _roots.heap.statement_context:
                                                        value_333 = local_t2p_l828_23cbb029ff_331
                                                        value_334 = _Cell(value_333)
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = "prefixIssues"
                                                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                                                        _stmt_stack[-1].append(value_336)
                                                        value_337 = _Cell(value_336)
                                                        _stmt_stack[-1].append(value_337)
                                                        value_338 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_334, value_337)
                                                        _stmt_stack[-1].append(value_338)
                                                        local_t2p_l829_99e41982d7_338 = value_338
                                                        _roots.scopes[-1].append(local_t2p_l829_99e41982d7_338)
                                                    with _roots.heap.statement_context:
                                                        value_340 = local_t2p_l828_23cbb029ff_331
                                                        value_341 = _Cell(value_340)
                                                        _stmt_stack[-1].append(value_341)
                                                        value_342 = local_t2p_l829_99e41982d7_338
                                                        value_343 = _Cell(value_342)
                                                        _stmt_stack[-1].append(value_343)
                                                        value_344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_341, value_343)
                                                        _stmt_stack[-1].append(value_344)
                                                        local_t2p_l830_503ec3ddf1_344 = value_344
                                                        _roots.scopes[-1].append(local_t2p_l830_503ec3ddf1_344)
                                                    value_346 = local_t2p_l830_503ec3ddf1_344
                                                    value_347 = _Cell(value_346)
                                                    _stmt_stack[-1].append(value_347)
                                                    value_348 = local_t2p_l828_23cbb029ff_331
                                                    value_349 = _Cell(value_348)
                                                    _stmt_stack[-1].append(value_349)
                                                    value_350 = local_t2p_l829_99e41982d7_338
                                                    value_351 = _Cell(value_350)
                                                    _stmt_stack[-1].append(value_351)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_352 = local_t2p_l795_04ea3e215e_6.get()
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = _Cell(value_352)
                                                            _stmt_stack[-1].append(value_353)
                                                            value_354 = local_t2p_l793_344a959441_4.get()
                                                            _stmt_stack[-1].append(value_354)
                                                            value_355 = _Cell(value_354)
                                                            _stmt_stack[-1].append(value_355)
                                                            value_356 = _Cell("issues")
                                                            _stmt_stack[-1].append(value_356)
                                                            value_357 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_355, value_356)
                                                            _stmt_stack[-1].append(value_357)
                                                            value_358 = _Cell(value_357)
                                                            _stmt_stack[-1].append(value_358)
                                                            value_359 = _roots.keep(_Vector([value_353, value_358], 2))
                                                            local_t2p_l831_ccd751c3fb_359 = _roots.bind(_Cell(value_359))
                                                        value_361 = _roots.keep(local_t2p_l831_ccd751c3fb_359)
                                                        value_362 = value_361
                                                    value_363 = _Cell(value_362)
                                                    _stmt_stack[-1].append(value_363)
                                                    value_364 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_347, value_349, value_351, value_363)
                                                    _stmt_stack[-1].append(value_364)
                                                    value_365 = value_364
                                                return value_365
                                            value_366 = _roots.keep(value_328())
                                            value_367 = _Cell(value_366)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_327, value_367)
                                        value_369 = _roots.keep(local_t2p_l827_cb9fe9de61_324)
                                        value_370 = value_369
                                    value_371 = _Cell(value_370)
                                    _stmt_stack[-1].append(value_371)
                                    value_372 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_319, value_321, value_323, value_371)
                                    _stmt_stack[-1].append(value_372)
                                    value_373 = value_372
                        else:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_374 = local_t2p_l794_27b0d47a26_5.get()
                                        _stmt_stack[-1].append(value_374)
                                        value_375 = _Cell(value_374)
                                        _stmt_stack[-1].append(value_375)
                                        value_376 = _Cell("issues")
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_375, value_376)
                                        _stmt_stack[-1].append(value_377)
                                        local_t2p_l832_11000a4a39_377 = value_377
                                        _roots.scopes[-1].append(local_t2p_l832_11000a4a39_377)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_379 = local_t2p_l832_11000a4a39_377
                                        value_380 = _Cell(value_379)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = "push"
                                        value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = _Cell(value_382)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_380, value_383)
                                        _stmt_stack[-1].append(value_384)
                                        local_t2p_l833_1647a4a6e9_384 = value_384
                                        _roots.scopes[-1].append(local_t2p_l833_1647a4a6e9_384)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_386 = local_t2p_l832_11000a4a39_377
                                        value_387 = _Cell(value_386)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = local_t2p_l833_1647a4a6e9_384
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_387, value_389)
                                        _stmt_stack[-1].append(value_390)
                                        local_t2p_l834_20f6b72b5c_390 = value_390
                                        _roots.scopes[-1].append(local_t2p_l834_20f6b72b5c_390)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_392 = local_t2p_l834_20f6b72b5c_390
                                    value_393 = _Cell(value_392)
                                    _stmt_stack[-1].append(value_393)
                                    value_394 = local_t2p_l832_11000a4a39_377
                                    value_395 = _Cell(value_394)
                                    _stmt_stack[-1].append(value_395)
                                    value_396 = local_t2p_l833_1647a4a6e9_384
                                    value_397 = _Cell(value_396)
                                    _stmt_stack[-1].append(value_397)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_398():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_399)
                                                        local_t2p_l835_11a38ffe53_399 = value_399
                                                        _roots.scopes[-1].append(local_t2p_l835_11a38ffe53_399)
                                                    with _roots.heap.statement_context:
                                                        value_401 = local_t2p_l835_11a38ffe53_399
                                                        value_402 = _Cell(value_401)
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_403)
                                                        value_404 = "map"
                                                        value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                                        _stmt_stack[-1].append(value_405)
                                                        value_406 = _Cell(value_405)
                                                        _stmt_stack[-1].append(value_406)
                                                        value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_402, value_403, value_406)
                                                    with _roots.heap.statement_context:
                                                        value_408 = local_t2p_l835_11a38ffe53_399
                                                        value_409 = _Cell(value_408)
                                                        _stmt_stack[-1].append(value_409)
                                                        value_410 = _Cell("code")
                                                        _stmt_stack[-1].append(value_410)
                                                        value_411 = "invalid_element"
                                                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                                                        _stmt_stack[-1].append(value_412)
                                                        value_413 = _Cell(value_412)
                                                        _stmt_stack[-1].append(value_413)
                                                        value_414 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_409, value_410, value_413)
                                                    with _roots.heap.statement_context:
                                                        value_415 = local_t2p_l835_11a38ffe53_399
                                                        value_416 = _Cell(value_415)
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = _Cell("input")
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = local_t2p_l796_5bc983b448_7.get()
                                                        _stmt_stack[-1].append(value_418)
                                                        value_419 = _Cell(value_418)
                                                        _stmt_stack[-1].append(value_419)
                                                        value_420 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_416, value_417, value_419)
                                                    with _roots.heap.statement_context:
                                                        value_421 = local_t2p_l835_11a38ffe53_399
                                                        value_422 = _Cell(value_421)
                                                        _stmt_stack[-1].append(value_422)
                                                        value_423 = _Cell("inst")
                                                        _stmt_stack[-1].append(value_423)
                                                        value_424 = local_t2p_l797_4bfa0013d6_8.get()
                                                        _stmt_stack[-1].append(value_424)
                                                        value_425 = _Cell(value_424)
                                                        _stmt_stack[-1].append(value_425)
                                                        value_426 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_422, value_423, value_425)
                                                    with _roots.heap.statement_context:
                                                        value_427 = local_t2p_l835_11a38ffe53_399
                                                        value_428 = _Cell(value_427)
                                                        _stmt_stack[-1].append(value_428)
                                                        value_429 = _Cell("key")
                                                        _stmt_stack[-1].append(value_429)
                                                        value_430 = local_t2p_l795_04ea3e215e_6.get()
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell(value_430)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_428, value_429, value_431)
                                                    with _roots.heap.statement_context:
                                                        value_433 = local_t2p_l835_11a38ffe53_399
                                                        value_434 = _Cell(value_433)
                                                        _stmt_stack[-1].append(value_434)
                                                        value_435 = _Cell("issues")
                                                        _stmt_stack[-1].append(value_435)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_436 = local_t2p_l793_344a959441_4.get()
                                                                _stmt_stack[-1].append(value_436)
                                                                value_437 = _Cell(value_436)
                                                                _stmt_stack[-1].append(value_437)
                                                                value_438 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_437, value_438)
                                                                _stmt_stack[-1].append(value_439)
                                                                local_t2p_l836_70b0063153_439 = value_439
                                                                _roots.scopes[-1].append(local_t2p_l836_70b0063153_439)
                                                            with _roots.heap.statement_context:
                                                                value_441 = local_t2p_l836_70b0063153_439
                                                                value_442 = _Cell(value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = "map"
                                                                value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = _Cell(value_444)
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_442, value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                local_t2p_l837_b176fe1916_446 = value_446
                                                                _roots.scopes[-1].append(local_t2p_l837_b176fe1916_446)
                                                            with _roots.heap.statement_context:
                                                                value_448 = local_t2p_l836_70b0063153_439
                                                                value_449 = _Cell(value_448)
                                                                _stmt_stack[-1].append(value_449)
                                                                value_450 = local_t2p_l837_b176fe1916_446
                                                                value_451 = _Cell(value_450)
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_449, value_451)
                                                                _stmt_stack[-1].append(value_452)
                                                                local_t2p_l838_d87e7a1018_452 = value_452
                                                                _roots.scopes[-1].append(local_t2p_l838_d87e7a1018_452)
                                                            value_454 = local_t2p_l838_d87e7a1018_452
                                                            value_455 = _Cell(value_454)
                                                            _stmt_stack[-1].append(value_455)
                                                            value_456 = local_t2p_l836_70b0063153_439
                                                            value_457 = _Cell(value_456)
                                                            _stmt_stack[-1].append(value_457)
                                                            value_458 = local_t2p_l837_b176fe1916_446
                                                            value_459 = _Cell(value_458)
                                                            _stmt_stack[-1].append(value_459)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_460 = _Cell("")
                                                                    _stmt_stack[-1].append(value_460)
                                                                    value_461 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_461)
                                                                    value_462 = _Cell("(iss) => util.finalizeIssue(iss, ctx, core.config())")
                                                                    _stmt_stack[-1].append(value_462)
                                                                    value_463 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_463)
                                                                    value_464 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_464)
                                                                    value_465 = local_t2p_l798_4cfe301086_9.get()
                                                                    _stmt_stack[-1].append(value_465)
                                                                    value_466 = _Cell(value_465)
                                                                    _stmt_stack[-1].append(value_466)
                                                                    def value_467(capture0):
                                                                        def invoke(argument1, argument2, argument3, argument4):
                                                                            return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_26879489fa(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                                        def clone():
                                                                            value_468 = capture0.get()
                                                                            value_469 = _storage._copy_e18b50ad06c684(value_468, True)
                                                                            value_470 = _Cell(value_469)
                                                                            return value_467(value_470)
                                                                        return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_26879489fa, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_26879489fa), (state, capture0,))
                                                                    value_471 = _roots.keep(value_467(value_466))
                                                                    value_472 = _Cell(value_471)
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_460, value_461, value_462, value_463, value_464, value_472)
                                                                    _stmt_stack[-1].append(value_473)
                                                                    value_474 = _Cell(value_473)
                                                                    _stmt_stack[-1].append(value_474)
                                                                    value_475 = _roots.keep(_Vector([value_474], 1))
                                                                    local_t2p_l839_a396722b54_475 = _roots.bind(_Cell(value_475))
                                                                value_477 = _roots.keep(local_t2p_l839_a396722b54_475)
                                                                value_478 = value_477
                                                            value_479 = _Cell(value_478)
                                                            _stmt_stack[-1].append(value_479)
                                                            value_480 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_455, value_457, value_459, value_479)
                                                            _stmt_stack[-1].append(value_480)
                                                            value_481 = value_480
                                                        value_482 = _Cell(value_481)
                                                        _stmt_stack[-1].append(value_482)
                                                        value_483 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_434, value_435, value_482)
                                                    value_484 = local_t2p_l835_11a38ffe53_399
                                                    value_485 = value_484
                                                return value_485
                                            value_486 = _roots.keep(value_398())
                                            value_487 = _Cell(value_486)
                                            _stmt_stack[-1].append(value_487)
                                            value_488 = _roots.keep(_Vector([value_487], 1))
                                            local_t2p_l840_306f836722_488 = _roots.bind(_Cell(value_488))
                                        value_490 = _roots.keep(local_t2p_l840_306f836722_488)
                                        value_491 = value_490
                                    value_492 = _Cell(value_491)
                                    _stmt_stack[-1].append(value_492)
                                    value_493 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_393, value_395, value_397, value_492)
                                    _stmt_stack[-1].append(value_493)
                                    value_494 = value_493
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_495 = local_t2p_l794_27b0d47a26_5.get()
                        _stmt_stack[-1].append(value_495)
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("value")
                        _stmt_stack[-1].append(value_497)
                        value_498 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_496, value_497)
                        _stmt_stack[-1].append(value_498)
                        local_t2p_l841_64d3f155f0_498 = value_498
                        _roots.scopes[-1].append(local_t2p_l841_64d3f155f0_498)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_500 = local_t2p_l841_64d3f155f0_498
                        value_501 = _Cell(value_500)
                        _stmt_stack[-1].append(value_501)
                        value_502 = "set"
                        value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_502,))
                        _stmt_stack[-1].append(value_503)
                        value_504 = _Cell(value_503)
                        _stmt_stack[-1].append(value_504)
                        value_505 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_501, value_504)
                        _stmt_stack[-1].append(value_505)
                        local_t2p_l842_6642327029_505 = value_505
                        _roots.scopes[-1].append(local_t2p_l842_6642327029_505)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_507 = local_t2p_l841_64d3f155f0_498
                        value_508 = _Cell(value_507)
                        _stmt_stack[-1].append(value_508)
                        value_509 = local_t2p_l842_6642327029_505
                        value_510 = _Cell(value_509)
                        _stmt_stack[-1].append(value_510)
                        value_511 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_508, value_510)
                        _stmt_stack[-1].append(value_511)
                        local_t2p_l843_fa5e63dcb0_511 = value_511
                        _roots.scopes[-1].append(local_t2p_l843_fa5e63dcb0_511)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_513 = local_t2p_l843_fa5e63dcb0_511
                    value_514 = _Cell(value_513)
                    _stmt_stack[-1].append(value_514)
                    value_515 = local_t2p_l841_64d3f155f0_498
                    value_516 = _Cell(value_515)
                    _stmt_stack[-1].append(value_516)
                    value_517 = local_t2p_l842_6642327029_505
                    value_518 = _Cell(value_517)
                    _stmt_stack[-1].append(value_518)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_519 = local_t2p_l792_e80decd9ae_3.get()
                            _stmt_stack[-1].append(value_519)
                            value_520 = _Cell(value_519)
                            _stmt_stack[-1].append(value_520)
                            value_521 = _Cell("value")
                            _stmt_stack[-1].append(value_521)
                            value_522 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_520, value_521)
                            _stmt_stack[-1].append(value_522)
                            value_523 = _Cell(value_522)
                            _stmt_stack[-1].append(value_523)
                            value_524 = local_t2p_l793_344a959441_4.get()
                            _stmt_stack[-1].append(value_524)
                            value_525 = _Cell(value_524)
                            _stmt_stack[-1].append(value_525)
                            value_526 = _Cell("value")
                            _stmt_stack[-1].append(value_526)
                            value_527 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_525, value_526)
                            _stmt_stack[-1].append(value_527)
                            value_528 = _Cell(value_527)
                            _stmt_stack[-1].append(value_528)
                            value_529 = _roots.keep(_Vector([value_523, value_528], 2))
                            local_t2p_l844_629c53ca5e_529 = _roots.bind(_Cell(value_529))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_531 = _roots.keep(local_t2p_l844_629c53ca5e_529)
                        value_532 = value_531
                    value_533 = _Cell(value_532)
                    _stmt_stack[-1].append(value_533)
                    value_534 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_514, value_516, value_518, value_533)
                    _stmt_stack[-1].append(value_534)
                    value_535 = value_534
            except (_Return, _Thrown) as _stmt_error:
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
                value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_536)
                return value_536
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5d57c4f20d = False
def fn____npm_cache_packages_e149b34141797f1bdf_5d57c4f20d(state, local_t2p_l929_04d031ed53_0, local_t2p_l930_8fc8a77fd2_1, local_t2p_l931_ee078de018_2, local_t2p_l932_91bedf4b7a_3, local_t2p_l933_33669da8e1_4, local_t2p_l934_aad8be63d6_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5d57c4f20d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d57c4f20d, unit_2128f912f635, unit_232313f05355, unit_31a6101285ef, unit_4232b63ffcb1, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d57c4f20d:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5d57c4f20d = True
    with state._heap.frame(state, (local_t2p_l929_04d031ed53_0, local_t2p_l930_8fc8a77fd2_1, local_t2p_l931_ee078de018_2, local_t2p_l932_91bedf4b7a_3, local_t2p_l933_33669da8e1_4, local_t2p_l934_aad8be63d6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("direction")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l935_a115a2bb49_9 = value_9
                _roots.scopes[-1].append(local_t2p_l935_a115a2bb49_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l932_91bedf4b7a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("issues")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("length")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_20 = local_t2p_l932_91bedf4b7a_3.get()
                                local_t2p_l936_06c9f58fca_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l936_06c9f58fca_20)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_22 = "aborted"
                                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                local_t2p_l937_05a72c8605_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l937_05a72c8605_23)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_25 = True
                                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                                    local_t2p_l938_4acf75f896_26 = value_26
                                    _roots.scopes[-1].append(local_t2p_l938_4acf75f896_26)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l936_06c9f58fca_20
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = local_t2p_l937_05a72c8605_23
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = local_t2p_l938_4acf75f896_26
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(True)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_29, value_31, value_33, value_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_36 = local_t2p_l938_4acf75f896_26
                                value_37 = value_36
                            value_38 = _roots.keep(value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = local_t2p_l932_91bedf4b7a_3.get()
                        _roots.operands[0].append(value_39)
                        return value_39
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
                value_40 = local_t2p_l935_a115a2bb49_9
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l934_aad8be63d6_5.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("direction")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l939_cbe7f05893_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l939_cbe7f05893_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l939_cbe7f05893_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                    if value_49:
                        value_51 = local_t2p_l939_cbe7f05893_45
                        value_50 = value_51
                    else:
                        value_52 = "forward"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_50 = value_53
                    value_54 = _roots.keep(value_50)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_41, value_55)
            except (_Return, _Thrown) as _stmt_error:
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
                value_57 = local_t2p_l935_a115a2bb49_9
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = "forward"
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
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
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_69 = _Cell("transformed")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(False)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_69, value_70)
                            _stmt_stack[-1].append(value_71)
                            local_t2p_l940_d44095e315_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l940_d44095e315_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l940_d44095e315_71
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                try:
                                    value_75 = local_t2p_l933_33669da8e1_4.get()
                                    local_t2p_l941_c4eb588b19_75 = value_75
                                    _roots.scopes[-1].append(local_t2p_l941_c4eb588b19_75)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_77 = local_t2p_l941_c4eb588b19_75
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = "transform"
                                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_78, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    local_t2p_l942_ac09700e8a_82 = value_82
                                    _roots.scopes[-1].append(local_t2p_l942_ac09700e8a_82)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l941_c4eb588b19_75
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = local_t2p_l942_ac09700e8a_82
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_85, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    local_t2p_l943_4bfd2f2df0_88 = value_88
                                    _roots.scopes[-1].append(local_t2p_l943_4bfd2f2df0_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l943_4bfd2f2df0_88
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = local_t2p_l941_c4eb588b19_75
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l942_ac09700e8a_82
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_96 = local_t2p_l932_91bedf4b7a_3.get()
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell(value_96)
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = _Cell("value")
                                        _stmt_stack[-1].append(value_98)
                                        value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = local_t2p_l932_91bedf4b7a_3.get()
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = _roots.keep(_Vector([value_100, value_102], 2))
                                        local_t2p_l944_216d3a158f_103 = _roots.bind(_Cell(value_103))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_105 = _roots.keep(local_t2p_l944_216d3a158f_103)
                                    value_106 = value_105
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_91, value_93, value_95, value_107)
                                _stmt_stack[-1].append(value_108)
                                value_109 = value_108
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_110)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_112 = local_t2p_l940_d44095e315_71
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell("Promise")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(True)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_116, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_115, value_119)
                            value_121 = value_120
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_121,))
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_123)
                            if value_124:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_125 = local_t2p_l940_d44095e315_71
                                            value_126 = _Cell(value_125)
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                            _stmt_stack[-1].append(value_127)
                                            local_t2p_l945_8ae1cd3c16_127 = value_127
                                            _roots.scopes[-1].append(local_t2p_l945_8ae1cd3c16_127)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_129 = local_t2p_l945_8ae1cd3c16_127
                                            value_130 = _Cell(value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = "then"
                                            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = _Cell(value_132)
                                            _stmt_stack[-1].append(value_133)
                                            value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_130, value_133)
                                            _stmt_stack[-1].append(value_134)
                                            local_t2p_l946_98d75d0a2a_134 = value_134
                                            _roots.scopes[-1].append(local_t2p_l946_98d75d0a2a_134)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_136 = local_t2p_l945_8ae1cd3c16_127
                                            value_137 = _Cell(value_136)
                                            _stmt_stack[-1].append(value_137)
                                            value_138 = local_t2p_l946_98d75d0a2a_134
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_137, value_139)
                                            _stmt_stack[-1].append(value_140)
                                            local_t2p_l947_dfaeb78d22_140 = value_140
                                            _roots.scopes[-1].append(local_t2p_l947_dfaeb78d22_140)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_142 = local_t2p_l947_dfaeb78d22_140
                                        value_143 = _Cell(value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = local_t2p_l945_8ae1cd3c16_127
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = local_t2p_l946_98d75d0a2a_134
                                        value_147 = _Cell(value_146)
                                        _stmt_stack[-1].append(value_147)
                                        def value_148():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_149 = _Cell("")
                                                    _stmt_stack[-1].append(value_149)
                                                    value_150 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = _Cell("(value) => handleCodecTxResult(result, value, def.out, ctx)")
                                                    _stmt_stack[-1].append(value_151)
                                                    value_152 = _Cell(False)
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = _Cell(True)
                                                    _stmt_stack[-1].append(value_153)
                                                    value_154 = local_t2p_l932_91bedf4b7a_3.get()
                                                    _stmt_stack[-1].append(value_154)
                                                    value_155 = _Cell(value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = local_t2p_l933_33669da8e1_4.get()
                                                    _stmt_stack[-1].append(value_156)
                                                    value_157 = _Cell(value_156)
                                                    _stmt_stack[-1].append(value_157)
                                                    value_158 = local_t2p_l934_aad8be63d6_5.get()
                                                    _stmt_stack[-1].append(value_158)
                                                    value_159 = _Cell(value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    def value_160(capture0, capture1, capture2):
                                                        def invoke(argument3, argument4, argument5, argument6):
                                                            return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_d397025be4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                        def clone():
                                                            value_161 = capture0.get()
                                                            value_162 = _storage._copy_e18b50ad06c684(value_161, True)
                                                            value_163 = _Cell(value_162)
                                                            value_164 = capture1.get()
                                                            value_165 = _storage._copy_e18b50ad06c684(value_164, True)
                                                            value_166 = _Cell(value_165)
                                                            value_167 = capture2.get()
                                                            value_168 = _storage._copy_e18b50ad06c684(value_167, True)
                                                            value_169 = _Cell(value_168)
                                                            return value_160(value_163, value_166, value_169)
                                                        return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_d397025be4, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_d397025be4), (state, capture0, capture1, capture2,))
                                                    value_170 = _roots.keep(value_160(value_155, value_157, value_159))
                                                    value_171 = _Cell(value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_149, value_150, value_151, value_152, value_153, value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = _Cell(value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = _roots.keep(_Vector([value_173], 1))
                                                    local_t2p_l948_6a49b6293e_174 = _roots.bind(_Cell(value_174))
                                                value_176 = _roots.keep(local_t2p_l948_6a49b6293e_174)
                                                value_177 = value_176
                                            return value_177
                                        value_178 = _roots.keep(value_148())
                                        value_179 = _Cell(value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_143, value_145, value_147, value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = value_180
                                    _roots.operands[0].append(value_181)
                                    return value_181
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_182 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:96243")
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell("handleCodecTxResult")
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(4.0)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell("function handleCodecTxResult(left, value, nextSchema, ctx) {\n    // Check if transform added any issues\n    if (left.issues.length) {\n        left.aborted = true;\n        return left;\n    }\n    return nextSchema._zod.run({ value, issues: left.issues }, ctx);\n}")
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(True)
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(True)
                            _stmt_stack[-1].append(value_187)
                            def value_188():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_188()
                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d), (state, ))
                            value_189 = _roots.keep(value_188())
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_182, value_183, value_184, value_185, value_186, value_187, value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_195 = local_t2p_l932_91bedf4b7a_3.get()
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = local_t2p_l940_d44095e315_71
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell(value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = local_t2p_l933_33669da8e1_4.get()
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell("out")
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_202, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = local_t2p_l934_aad8be63d6_5.get()
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = _Cell(value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_208 = _roots.keep(_Vector([value_196, value_200, value_205, value_207], 4))
                                    local_t2p_l949_8b2ab5495f_208 = _roots.bind(_Cell(value_208))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_210 = _roots.keep(local_t2p_l949_8b2ab5495f_208)
                                value_211 = value_210
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell("handleCodecTxResult")
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(True)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_192, value_194, value_212, value_213, value_214)
                            _stmt_stack[-1].append(value_215)
                            _roots.operands[0].append(value_215)
                            return value_215
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_216 = _Cell("transformed")
                            _stmt_stack[-1].append(value_216)
                            value_217 = _Cell(False)
                            _stmt_stack[-1].append(value_217)
                            value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_216, value_217)
                            _stmt_stack[-1].append(value_218)
                            local_t2p_l950_7de07bd2bf_218 = value_218
                            _roots.scopes[-1].append(local_t2p_l950_7de07bd2bf_218)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_220 = local_t2p_l950_7de07bd2bf_218
                            value_221 = _Cell(value_220)
                            _stmt_stack[-1].append(value_221)
                            with _roots.heap.scope_context:
                                try:
                                    value_222 = local_t2p_l933_33669da8e1_4.get()
                                    local_t2p_l951_11288e5c97_222 = value_222
                                    _roots.scopes[-1].append(local_t2p_l951_11288e5c97_222)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_224 = local_t2p_l951_11288e5c97_222
                                    value_225 = _Cell(value_224)
                                    _stmt_stack[-1].append(value_225)
                                    value_226 = "reverseTransform"
                                    value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                    _stmt_stack[-1].append(value_227)
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_225, value_228)
                                    _stmt_stack[-1].append(value_229)
                                    local_t2p_l952_472874aa9d_229 = value_229
                                    _roots.scopes[-1].append(local_t2p_l952_472874aa9d_229)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_231 = local_t2p_l951_11288e5c97_222
                                    value_232 = _Cell(value_231)
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = local_t2p_l952_472874aa9d_229
                                    value_234 = _Cell(value_233)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_232, value_234)
                                    _stmt_stack[-1].append(value_235)
                                    local_t2p_l953_200146000a_235 = value_235
                                    _roots.scopes[-1].append(local_t2p_l953_200146000a_235)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_237 = local_t2p_l953_200146000a_235
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                value_239 = local_t2p_l951_11288e5c97_222
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = local_t2p_l952_472874aa9d_229
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_243 = local_t2p_l932_91bedf4b7a_3.get()
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = _Cell("value")
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_244, value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = _Cell(value_246)
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = local_t2p_l932_91bedf4b7a_3.get()
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = _Cell(value_248)
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _roots.keep(_Vector([value_247, value_249], 2))
                                        local_t2p_l954_f29885f9c6_250 = _roots.bind(_Cell(value_250))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_252 = _roots.keep(local_t2p_l954_f29885f9c6_250)
                                    value_253 = value_252
                                value_254 = _Cell(value_253)
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_238, value_240, value_242, value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = value_255
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_221, value_257)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_259 = local_t2p_l950_7de07bd2bf_218
                            value_260 = _Cell(value_259)
                            _stmt_stack[-1].append(value_260)
                            value_261 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = _Cell("Promise")
                            _stmt_stack[-1].append(value_263)
                            value_264 = _Cell(True)
                            _stmt_stack[-1].append(value_264)
                            value_265 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_263, value_264)
                            _stmt_stack[-1].append(value_265)
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_262, value_266)
                            value_268 = value_267
                            value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_268,))
                            _stmt_stack[-1].append(value_269)
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_270)
                            if value_271:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_272 = local_t2p_l950_7de07bd2bf_218
                                            value_273 = _Cell(value_272)
                                            _stmt_stack[-1].append(value_273)
                                            value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273)
                                            _stmt_stack[-1].append(value_274)
                                            local_t2p_l955_ed4038ec66_274 = value_274
                                            _roots.scopes[-1].append(local_t2p_l955_ed4038ec66_274)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_276 = local_t2p_l955_ed4038ec66_274
                                            value_277 = _Cell(value_276)
                                            _stmt_stack[-1].append(value_277)
                                            value_278 = "then"
                                            value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                                            _stmt_stack[-1].append(value_279)
                                            value_280 = _Cell(value_279)
                                            _stmt_stack[-1].append(value_280)
                                            value_281 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_277, value_280)
                                            _stmt_stack[-1].append(value_281)
                                            local_t2p_l956_b36f784e82_281 = value_281
                                            _roots.scopes[-1].append(local_t2p_l956_b36f784e82_281)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_283 = local_t2p_l955_ed4038ec66_274
                                            value_284 = _Cell(value_283)
                                            _stmt_stack[-1].append(value_284)
                                            value_285 = local_t2p_l956_b36f784e82_281
                                            value_286 = _Cell(value_285)
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_284, value_286)
                                            _stmt_stack[-1].append(value_287)
                                            local_t2p_l957_c869e195b8_287 = value_287
                                            _roots.scopes[-1].append(local_t2p_l957_c869e195b8_287)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_289 = local_t2p_l957_c869e195b8_287
                                        value_290 = _Cell(value_289)
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = local_t2p_l955_ed4038ec66_274
                                        value_292 = _Cell(value_291)
                                        _stmt_stack[-1].append(value_292)
                                        value_293 = local_t2p_l956_b36f784e82_281
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        def value_295():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_296 = _Cell("")
                                                    _stmt_stack[-1].append(value_296)
                                                    value_297 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_297)
                                                    value_298 = _Cell("(value) => handleCodecTxResult(result, value, def.in, ctx)")
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = _Cell(False)
                                                    _stmt_stack[-1].append(value_299)
                                                    value_300 = _Cell(True)
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = local_t2p_l932_91bedf4b7a_3.get()
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = _Cell(value_301)
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = local_t2p_l933_33669da8e1_4.get()
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = local_t2p_l934_aad8be63d6_5.get()
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = _Cell(value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    def value_307(capture0, capture1, capture2):
                                                        def invoke(argument3, argument4, argument5, argument6):
                                                            return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_84f8b1820e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                        def clone():
                                                            value_308 = capture0.get()
                                                            value_309 = _storage._copy_e18b50ad06c684(value_308, True)
                                                            value_310 = _Cell(value_309)
                                                            value_311 = capture1.get()
                                                            value_312 = _storage._copy_e18b50ad06c684(value_311, True)
                                                            value_313 = _Cell(value_312)
                                                            value_314 = capture2.get()
                                                            value_315 = _storage._copy_e18b50ad06c684(value_314, True)
                                                            value_316 = _Cell(value_315)
                                                            return value_307(value_310, value_313, value_316)
                                                        return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_84f8b1820e, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_84f8b1820e), (state, capture0, capture1, capture2,))
                                                    value_317 = _roots.keep(value_307(value_302, value_304, value_306))
                                                    value_318 = _Cell(value_317)
                                                    _stmt_stack[-1].append(value_318)
                                                    value_319 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_296, value_297, value_298, value_299, value_300, value_318)
                                                    _stmt_stack[-1].append(value_319)
                                                    value_320 = _Cell(value_319)
                                                    _stmt_stack[-1].append(value_320)
                                                    value_321 = _roots.keep(_Vector([value_320], 1))
                                                    local_t2p_l958_98f1915cd5_321 = _roots.bind(_Cell(value_321))
                                                value_323 = _roots.keep(local_t2p_l958_98f1915cd5_321)
                                                value_324 = value_323
                                            return value_324
                                        value_325 = _roots.keep(value_295())
                                        value_326 = _Cell(value_325)
                                        _stmt_stack[-1].append(value_326)
                                        value_327 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_290, value_292, value_294, value_326)
                                        _stmt_stack[-1].append(value_327)
                                        value_328 = value_327
                                    _roots.operands[0].append(value_328)
                                    return value_328
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_329 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:96243")
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell("handleCodecTxResult")
                            _stmt_stack[-1].append(value_330)
                            value_331 = _Cell(4.0)
                            _stmt_stack[-1].append(value_331)
                            value_332 = _Cell("function handleCodecTxResult(left, value, nextSchema, ctx) {\n    // Check if transform added any issues\n    if (left.issues.length) {\n        left.aborted = true;\n        return left;\n    }\n    return nextSchema._zod.run({ value, issues: left.issues }, ctx);\n}")
                            _stmt_stack[-1].append(value_332)
                            value_333 = _Cell(True)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(True)
                            _stmt_stack[-1].append(value_334)
                            def value_335():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_335()
                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d), (state, ))
                            value_336 = _roots.keep(value_335())
                            value_337 = _Cell(value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_329, value_330, value_331, value_332, value_333, value_334, value_337)
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_340)
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_342 = local_t2p_l932_91bedf4b7a_3.get()
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = local_t2p_l950_7de07bd2bf_218
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = local_t2p_l933_33669da8e1_4.get()
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _Cell("in")
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_349, value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = _Cell(value_351)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = local_t2p_l934_aad8be63d6_5.get()
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = _Cell(value_353)
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = _roots.keep(_Vector([value_343, value_347, value_352, value_354], 4))
                                    local_t2p_l959_2bb5b029e5_355 = _roots.bind(_Cell(value_355))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_357 = _roots.keep(local_t2p_l959_2bb5b029e5_355)
                                value_358 = value_357
                            value_359 = _Cell(value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell("handleCodecTxResult")
                            _stmt_stack[-1].append(value_360)
                            value_361 = _Cell(True)
                            _stmt_stack[-1].append(value_361)
                            value_362 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_339, value_341, value_359, value_360, value_361)
                            _stmt_stack[-1].append(value_362)
                            _roots.operands[0].append(value_362)
                            return value_362
                        except (_Return, _Thrown) as _stmt_error:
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
                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_363)
                return value_363
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0101d65085 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0101d65085(state, local_t2p_l960_822107ecc4_0, local_t2p_l961_2d46d8b4ae_1, local_t2p_l962_0bd80b9ec5_2, local_t2p_l963_56f6105e34_3, local_t2p_l964_7a71a6f838_4, local_t2p_l965_1be1a4cd78_5, local_t2p_l966_8e3c83d514_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0101d65085"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0101d65085, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0101d65085:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0101d65085 = True
    with state._heap.frame(state, (local_t2p_l960_822107ecc4_0, local_t2p_l961_2d46d8b4ae_1, local_t2p_l962_0bd80b9ec5_2, local_t2p_l963_56f6105e34_3, local_t2p_l964_7a71a6f838_4, local_t2p_l965_1be1a4cd78_5, local_t2p_l966_8e3c83d514_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l963_56f6105e34_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("issues")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("length")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_17 = local_t2p_l963_56f6105e34_3.get()
                                local_t2p_l967_d5ebaad8cd_17 = value_17
                                _roots.scopes[-1].append(local_t2p_l967_d5ebaad8cd_17)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_19 = "aborted"
                                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                                local_t2p_l968_65a52202e9_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l968_65a52202e9_20)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_22 = True
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                                    local_t2p_l969_1e297a988f_23 = value_23
                                    _roots.scopes[-1].append(local_t2p_l969_1e297a988f_23)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_25 = local_t2p_l967_d5ebaad8cd_17
                                    value_26 = _Cell(value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = local_t2p_l968_65a52202e9_20
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = local_t2p_l969_1e297a988f_23
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_26, value_28, value_30, value_31)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = local_t2p_l969_1e297a988f_23
                                value_34 = value_33
                            value_35 = _roots.keep(value_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = local_t2p_l963_56f6105e34_3.get()
                        _roots.operands[0].append(value_36)
                        return value_36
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
                        value_37 = local_t2p_l965_1be1a4cd78_5.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("_zod")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l970_28eefd140d_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l970_28eefd140d_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l970_28eefd140d_40
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = "run"
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_43, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l971_7d5ffef7e2_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l971_7d5ffef7e2_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l970_28eefd140d_40
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l971_7d5ffef7e2_47
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l972_aad8dd7193_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l972_aad8dd7193_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l972_aad8dd7193_53
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l970_28eefd140d_40
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l971_7d5ffef7e2_47
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_61)
                                    local_t2p_l973_88efa1536a_61 = value_61
                                    _roots.scopes[-1].append(local_t2p_l973_88efa1536a_61)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_63 = local_t2p_l973_88efa1536a_61
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell("value")
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l964_7a71a6f838_4.get()
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_64, value_65, value_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l973_88efa1536a_61
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("issues")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = local_t2p_l963_56f6105e34_3.get()
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell("issues")
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = local_t2p_l973_88efa1536a_61
                                value_79 = value_78
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l966_8e3c83d514_6.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _roots.keep(_Vector([value_80, value_82], 2))
                            local_t2p_l974_6c445a6902_83 = _roots.bind(_Cell(value_83))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_85 = _roots.keep(local_t2p_l974_6c445a6902_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_56, value_58, value_60, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
                _roots.operands[0].append(value_89)
                return value_89
            except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8ab3647427 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8ab3647427(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8ab3647427"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ab3647427, unit_05c5b9600a1d, unit_0fd696333616, unit_27fa1200fdb8, unit_53c7f5009b29, unit_54ba92d0e240, unit_b46ff0af19d6, unit_cf0af30de88f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ab3647427:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import versions_39423045f3 as unit_53c7f5009b29
        from pcc_npm_zod.units.v4.core import doc_560fa9d200 as unit_54ba92d0e240
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_npm_zod.units.v4.core import checks_200a5b4b9e as unit_cf0af30de88f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8ab3647427 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8c89678a12.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_f735a0e1ca.get()
                value_6 = _Cell(value_5)
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                value_8 = _Cell(value_7)
                value_9 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                value_10 = _Cell(value_9)
                value_11 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_12 = _Cell(value_11)
                value_13 = state.global____npm_cache_packages_e149b34141797f1bdf_6b839e4cc7.get()
                value_14 = _Cell(value_13)
                value_15 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_16 = _Cell(value_15)
                value_17 = _Vector([value_2, value_4, value_6, value_8, value_10, value_12, value_14, value_16], 8)
                local_t2p_l1405_b7bec9590d_17 = _roots.bind(_Cell(value_17))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_19 = local_t2p_l1405_b7bec9590d_17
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a29f0179f0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a29f0179f0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a29f0179f0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a29f0179f0, unit_267b7e6535c3, unit_5f1acd6a945c, unit_af5bb352bec5, unit_b2f09dbb9d56
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a29f0179f0:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a29f0179f0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("Doc")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("./doc.js")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_a1b5f8231c(state)
                    def clone():
                        return value_3()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_a1b5f8231c, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_a1b5f8231c), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("parse")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("./parse.js")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b(state)
                    def clone():
                        return value_10()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("./parse.js")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b(state)
                    def clone():
                        return value_17()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("version")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("./versions.js")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79(state)
                    def clone():
                        return value_24()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_3a425d3e79), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _roots.keep(_Vector([value_7, value_14, value_21, value_28], 4))
                local_t2p_l1407_8ae3dcc2cb_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l1407_8ae3dcc2cb_29
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c = False
def fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_548077dd7c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97cb463372 = False
def fn____npm_cache_packages_e149b34141797f1bdf_97cb463372(state, local_t2p_l1420_5cc24457d0_0, local_t2p_l1421_7a7f85c6ff_1, local_t2p_l1422_0c1ef68a4a_2, local_t2p_l1423_b61c97da51_3, local_t2p_l1424_668479c746_4, local_t2p_l1425_1dcc05f7da_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97cb463372"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97cb463372, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97cb463372:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97cb463372 = True
    with state._heap.frame(state, (local_t2p_l1420_5cc24457d0_0, local_t2p_l1421_7a7f85c6ff_1, local_t2p_l1422_0c1ef68a4a_2, local_t2p_l1423_b61c97da51_3, local_t2p_l1424_668479c746_4, local_t2p_l1425_1dcc05f7da_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1425_1dcc05f7da_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_8, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_167636f827 = False
def fn____npm_cache_packages_e149b34141797f1bdf_167636f827(state, local_t2p_l1844_94b0f3c920_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_167636f827"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_167636f827, unit_a28d0c353178, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_167636f827:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_167636f827 = True
    with state._heap.frame(state, (local_t2p_l1844_94b0f3c920_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1844_94b0f3c920_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = local_t2p_l1844_94b0f3c920_0.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("@t2:async:5667:5723:result")
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1844_94b0f3c920_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_ca914b41a6(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_ca914b41a6, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_ca914b41a6), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ad80a40532 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ad80a40532(state, local_t2p_l1966_03eb18d02c_0, local_t2p_l1967_f4d726422e_1, local_t2p_l1968_aa7fe8e065_2, local_t2p_l1969_f58017f353_3, local_t2p_l1970_b71adb3bff_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ad80a40532"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad80a40532, unit_0fd696333616, unit_232313f05355, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad80a40532:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ad80a40532 = True
    with state._heap.frame(state, (local_t2p_l1966_03eb18d02c_0, local_t2p_l1967_f4d726422e_1, local_t2p_l1968_aa7fe8e065_2, local_t2p_l1969_f58017f353_3, local_t2p_l1970_b71adb3bff_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_6 = local_t2p_l1970_b71adb3bff_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("version")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                if value_11:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_12 = _Cell("versionMap")
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell(False)
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                            _stmt_stack[-1].append(value_14)
                            local_t2p_l1971_717629dd55_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l1971_717629dd55_14)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = _Cell("v")
                            _stmt_stack[-1].append(value_16)
                            value_17 = _Cell(False)
                            _stmt_stack[-1].append(value_17)
                            value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                            _stmt_stack[-1].append(value_18)
                            local_t2p_l1972_777f13de07_18 = _roots.bind(_Cell(value_18))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_20 = local_t2p_l1971_717629dd55_14
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_22 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_22)
                                    local_t2p_l1973_2f094d1985_22 = value_22
                                    _roots.scopes[-1].append(local_t2p_l1973_2f094d1985_22)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_24 = local_t2p_l1973_2f094d1985_22
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell("v1")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = 1.0
                                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_25, value_26, value_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l1973_2f094d1985_22
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = _Cell("v2")
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = 2.0
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_32, value_33, value_36)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_38 = local_t2p_l1973_2f094d1985_22
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell("v3")
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = 3.0
                                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_39, value_40, value_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_45 = local_t2p_l1973_2f094d1985_22
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell("v4")
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = 4.0
                                    value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_48,))
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_46, value_47, value_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_52 = local_t2p_l1973_2f094d1985_22
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = _Cell("v5")
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = 5.0
                                    value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_55,))
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_53, value_54, value_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l1973_2f094d1985_22
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("v6")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = 6.0
                                    value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_62,))
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_60, value_61, value_64)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_66 = local_t2p_l1973_2f094d1985_22
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell("v7")
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = 7.0
                                    value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_69,))
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_67, value_68, value_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l1973_2f094d1985_22
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("v8")
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = 8.0
                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_76,))
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_80 = local_t2p_l1973_2f094d1985_22
                                value_81 = value_80
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_82)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_84 = local_t2p_l1972_777f13de07_18.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l1971_717629dd55_14
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l1970_b71adb3bff_4.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("version")
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_89, value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_96)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_98 = local_t2p_l1972_777f13de07_18.get()
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("undefined")
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(True)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_102, value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_101, value_105)
                            value_107 = value_106
                            value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_107,))
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_109)
                            if value_110:
                                _stmt_stack.append([])
                                try:
                                    value_111 = _Cell("Error")
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(True)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_111, value_112)
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_115 = "Invalid UUID version: \""
                                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = local_t2p_l1970_b71adb3bff_4.get()
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = _Cell("version")
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                                            _stmt_stack[-1].append(value_121)
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_122)
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = _Cell(value_123)
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = "\""
                                            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                                            _stmt_stack[-1].append(value_126)
                                            value_127 = _Cell(value_126)
                                            _stmt_stack[-1].append(value_127)
                                            value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_124, value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell(value_128)
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_117, value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = _Cell(value_130)
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = _roots.keep(_Vector([value_131], 1))
                                            local_t2p_l1974_d7cbbe605a_132 = _roots.bind(_Cell(value_132))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_134 = _roots.keep(local_t2p_l1974_d7cbbe605a_132)
                                        value_135 = value_134
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_114, value_136)
                                    _stmt_stack[-1].append(value_137)
                                    raise _Thrown("_exception_e18b50ad06c684", value_137, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_138 = local_t2p_l1970_b71adb3bff_4.get()
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell("pattern")
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    local_t2p_l1975_bfdb10d27a_141 = value_141
                                    _roots.scopes[-1].append(local_t2p_l1975_bfdb10d27a_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_143 = local_t2p_l1975_bfdb10d27a_141
                                value_144 = value_143.tag
                                value_145 = value_144 == 0
                                value_146 = value_145
                                if not value_145:
                                    value_147 = local_t2p_l1975_bfdb10d27a_141
                                    value_148 = value_147.tag
                                    value_149 = value_148 == 1
                                    value_146 = value_149
                                if value_146:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_151 = local_t2p_l1970_b71adb3bff_4.get()
                                            local_t2p_l1976_c970d5e38d_151 = _roots.bind(_Cell(value_151))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_153 = "pattern"
                                            value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                            local_t2p_l1977_65456ad143_154 = _roots.bind(_Cell(value_154))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_156():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_157 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = _Cell(value_157)
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            local_t2p_l1978_833417d2ba_159 = value_159
                                                            _roots.scopes[-1].append(local_t2p_l1978_833417d2ba_159)
                                                        with _roots.heap.statement_context:
                                                            value_161 = local_t2p_l1978_833417d2ba_159
                                                            value_162 = _Cell(value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = "uuid"
                                                            value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_163,))
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_162, value_165)
                                                            _stmt_stack[-1].append(value_166)
                                                            local_t2p_l1979_35e71cff7b_166 = value_166
                                                            _roots.scopes[-1].append(local_t2p_l1979_35e71cff7b_166)
                                                        with _roots.heap.statement_context:
                                                            value_168 = local_t2p_l1978_833417d2ba_159
                                                            value_169 = _Cell(value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = local_t2p_l1979_35e71cff7b_166
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_169, value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            local_t2p_l1980_83959ea4b5_172 = value_172
                                                            _roots.scopes[-1].append(local_t2p_l1980_83959ea4b5_172)
                                                        value_174 = local_t2p_l1980_83959ea4b5_172
                                                        value_175 = _Cell(value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = local_t2p_l1978_833417d2ba_159
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = local_t2p_l1979_35e71cff7b_166
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_180 = local_t2p_l1972_777f13de07_18.get()
                                                                _stmt_stack[-1].append(value_180)
                                                                value_181 = _Cell(value_180)
                                                                _stmt_stack[-1].append(value_181)
                                                                value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                                                                _stmt_stack[-1].append(value_182)
                                                                value_183 = _Cell(value_182)
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _roots.keep(_Vector([value_183], 1))
                                                                local_t2p_l1981_c0379a5fc1_184 = _roots.bind(_Cell(value_184))
                                                            value_186 = _roots.keep(local_t2p_l1981_c0379a5fc1_184)
                                                            value_187 = value_186
                                                        value_188 = _Cell(value_187)
                                                        _stmt_stack[-1].append(value_188)
                                                        value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_175, value_177, value_179, value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = value_189
                                                    local_t2p_l1982_6cf48d280e_190 = value_190
                                                    _roots.scopes[-1].append(local_t2p_l1982_6cf48d280e_190)
                                                _stmt_stack.append([])
                                                try:
                                                    value_192 = local_t2p_l1976_c970d5e38d_151.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = _Cell(value_192)
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = local_t2p_l1977_65456ad143_154.get()
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = local_t2p_l1982_6cf48d280e_190
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = _Cell(True)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_193, value_195, value_197, value_198)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_200 = local_t2p_l1982_6cf48d280e_190
                                                value_201 = value_200
                                            return value_201
                                        value_202 = _roots.keep(value_156())
                                        value_203 = value_202
                                    value_150 = value_203
                                else:
                                    value_204 = local_t2p_l1975_bfdb10d27a_141
                                    value_150 = value_204
                                value_205 = _roots.keep(value_150)
                else:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_206 = local_t2p_l1970_b71adb3bff_4.get()
                                _stmt_stack[-1].append(value_206)
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                value_208 = _Cell("pattern")
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_207, value_208)
                                _stmt_stack[-1].append(value_209)
                                local_t2p_l1983_bde9d906fe_209 = value_209
                                _roots.scopes[-1].append(local_t2p_l1983_bde9d906fe_209)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_211 = local_t2p_l1983_bde9d906fe_209
                            value_212 = value_211.tag
                            value_213 = value_212 == 0
                            value_214 = value_213
                            if not value_213:
                                value_215 = local_t2p_l1983_bde9d906fe_209
                                value_216 = value_215.tag
                                value_217 = value_216 == 1
                                value_214 = value_217
                            if value_214:
                                with _roots.heap.scope_context:
                                    try:
                                        value_219 = local_t2p_l1970_b71adb3bff_4.get()
                                        local_t2p_l1984_2b51bcf4b0_219 = value_219
                                        _roots.scopes[-1].append(local_t2p_l1984_2b51bcf4b0_219)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    try:
                                        value_221 = "pattern"
                                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                                        local_t2p_l1985_5cf8a280ac_222 = value_222
                                        _roots.scopes[-1].append(local_t2p_l1985_5cf8a280ac_222)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_224():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_225 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = _Cell(value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        local_t2p_l1986_f10bbc911d_227 = value_227
                                                        _roots.scopes[-1].append(local_t2p_l1986_f10bbc911d_227)
                                                    with _roots.heap.statement_context:
                                                        value_229 = local_t2p_l1986_f10bbc911d_227
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = "uuid"
                                                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = _Cell(value_232)
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_230, value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        local_t2p_l1987_b6d538e9cc_234 = value_234
                                                        _roots.scopes[-1].append(local_t2p_l1987_b6d538e9cc_234)
                                                    with _roots.heap.statement_context:
                                                        value_236 = local_t2p_l1986_f10bbc911d_227
                                                        value_237 = _Cell(value_236)
                                                        _stmt_stack[-1].append(value_237)
                                                        value_238 = local_t2p_l1987_b6d538e9cc_234
                                                        value_239 = _Cell(value_238)
                                                        _stmt_stack[-1].append(value_239)
                                                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_237, value_239)
                                                        _stmt_stack[-1].append(value_240)
                                                        local_t2p_l1988_484bf9175f_240 = value_240
                                                        _roots.scopes[-1].append(local_t2p_l1988_484bf9175f_240)
                                                    value_242 = local_t2p_l1988_484bf9175f_240
                                                    value_243 = _Cell(value_242)
                                                    _stmt_stack[-1].append(value_243)
                                                    value_244 = local_t2p_l1986_f10bbc911d_227
                                                    value_245 = _Cell(value_244)
                                                    _stmt_stack[-1].append(value_245)
                                                    value_246 = local_t2p_l1987_b6d538e9cc_234
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_248 = _Vector([], 0)
                                                            local_t2p_l1989_b097d7e915_248 = _roots.bind(_Cell(value_248))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_250 = _roots.keep(local_t2p_l1989_b097d7e915_248)
                                                        value_251 = value_250
                                                    value_252 = _Cell(value_251)
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_243, value_245, value_247, value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    value_254 = value_253
                                                return value_254
                                            value_255 = _roots.keep(value_224())
                                            local_t2p_l1990_3d7817d003_255 = value_255
                                            _roots.scopes[-1].append(local_t2p_l1990_3d7817d003_255)
                                        _stmt_stack.append([])
                                        try:
                                            value_257 = local_t2p_l1984_2b51bcf4b0_219
                                            value_258 = _Cell(value_257)
                                            _stmt_stack[-1].append(value_258)
                                            value_259 = local_t2p_l1985_5cf8a280ac_222
                                            value_260 = _Cell(value_259)
                                            _stmt_stack[-1].append(value_260)
                                            value_261 = local_t2p_l1990_3d7817d003_255
                                            value_262 = _Cell(value_261)
                                            _stmt_stack[-1].append(value_262)
                                            value_263 = _Cell(True)
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_258, value_260, value_262, value_263)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_265 = local_t2p_l1990_3d7817d003_255
                                        value_266 = value_265
                                    value_267 = _roots.keep(value_266)
                                value_218 = value_267
                            else:
                                value_268 = local_t2p_l1983_bde9d906fe_209
                                value_218 = value_268
                            value_269 = _roots.keep(value_218)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_270 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_271, value_272)
                        _stmt_stack[-1].append(value_273)
                        local_t2p_l1991_c8a5228dd7_273 = value_273
                        _roots.scopes[-1].append(local_t2p_l1991_c8a5228dd7_273)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_275 = local_t2p_l1991_c8a5228dd7_273
                        value_276 = _Cell(value_275)
                        _stmt_stack[-1].append(value_276)
                        value_277 = "init"
                        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_276, value_279)
                        _stmt_stack[-1].append(value_280)
                        local_t2p_l1992_067d0656f1_280 = value_280
                        _roots.scopes[-1].append(local_t2p_l1992_067d0656f1_280)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_282 = local_t2p_l1991_c8a5228dd7_273
                        value_283 = _Cell(value_282)
                        _stmt_stack[-1].append(value_283)
                        value_284 = local_t2p_l1992_067d0656f1_280
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_283, value_285)
                        _stmt_stack[-1].append(value_286)
                        local_t2p_l1993_5c4acc44af_286 = value_286
                        _roots.scopes[-1].append(local_t2p_l1993_5c4acc44af_286)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_288 = local_t2p_l1993_5c4acc44af_286
                    value_289 = _Cell(value_288)
                    _stmt_stack[-1].append(value_289)
                    value_290 = local_t2p_l1991_c8a5228dd7_273
                    value_291 = _Cell(value_290)
                    _stmt_stack[-1].append(value_291)
                    value_292 = local_t2p_l1992_067d0656f1_280
                    value_293 = _Cell(value_292)
                    _stmt_stack[-1].append(value_293)
                    with _roots.heap.scope_context:
                        try:
                            value_294 = local_t2p_l1969_f58017f353_3.get()
                            value_295 = _Cell(value_294)
                            value_296 = local_t2p_l1970_b71adb3bff_4.get()
                            value_297 = _Cell(value_296)
                            value_298 = _Vector([value_295, value_297], 2)
                            local_t2p_l1994_71b75ba5a0_298 = _roots.bind(_Cell(value_298))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_300 = _roots.keep(local_t2p_l1994_71b75ba5a0_298)
                        value_301 = value_300
                    value_302 = _Cell(value_301)
                    _stmt_stack[-1].append(value_302)
                    value_303 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_289, value_291, value_293, value_302)
                    _stmt_stack[-1].append(value_303)
                    value_304 = value_303
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_305)
                raise _Return(value_305)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_11449508f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_11449508f6(state, local_t2p_l2268_b089d2ef09_0, local_t2p_l2269_a01c996eda_1, local_t2p_l2270_5d98dda04f_2, local_t2p_l2271_6e7c434a92_3, local_t2p_l2272_3a3034b26b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_11449508f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_11449508f6, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_11449508f6:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_11449508f6 = True
    with state._heap.frame(state, (local_t2p_l2268_b089d2ef09_0, local_t2p_l2269_a01c996eda_1, local_t2p_l2270_5d98dda04f_2, local_t2p_l2271_6e7c434a92_3, local_t2p_l2272_3a3034b26b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2272_3a3034b26b_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2273_27c24d3fb4_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2273_27c24d3fb4_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2273_27c24d3fb4_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2273_27c24d3fb4_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2272_3a3034b26b_4.get()
                                local_t2p_l2274_fd9289a24d_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2274_fd9289a24d_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2275_b868aa19b7_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2275_b868aa19b7_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("date")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2276_d5d6ecaea4_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2276_d5d6ecaea4_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2274_fd9289a24d_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2275_b868aa19b7_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2276_d5d6ecaea4_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l2276_d5d6ecaea4_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2273_27c24d3fb4_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2277_ea4ee45495_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2277_ea4ee45495_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2277_ea4ee45495_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2278_1ac2de322d_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2278_1ac2de322d_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2277_ea4ee45495_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2278_1ac2de322d_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2279_cf686790b4_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2279_cf686790b4_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2279_cf686790b4_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2277_ea4ee45495_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2278_1ac2de322d_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2271_6e7c434a92_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2272_3a3034b26b_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2280_3e4f9a1b51_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2280_3e4f9a1b51_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5be177b9a8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5be177b9a8(state, local_t2p_l2336_749f3353a0_0, local_t2p_l2337_9ad04fbb3f_1, local_t2p_l2338_8fc45c7d22_2, local_t2p_l2339_171167be62_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5be177b9a8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5be177b9a8, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5be177b9a8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5be177b9a8 = True
    with state._heap.frame(state, (local_t2p_l2336_749f3353a0_0, local_t2p_l2337_9ad04fbb3f_1, local_t2p_l2338_8fc45c7d22_2, local_t2p_l2339_171167be62_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2339_171167be62_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2336_749f3353a0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2337_9ad04fbb3f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2339_171167be62_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2339_171167be62_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_18c7a3c7d3(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_48e504ac60 = False
def fn____npm_cache_packages_e149b34141797f1bdf_48e504ac60(state, local_t2p_l2643_b630276fe1_0, local_t2p_l2644_0ead6f4b59_1, local_t2p_l2645_da16324bab_2, local_t2p_l2646_8ecc23b773_3, local_t2p_l2647_a934dd05c8_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_48e504ac60"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_48e504ac60, unit_0fd696333616, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f22fe843b75e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_48e504ac60:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_48e504ac60 = True
    with state._heap.frame(state, (local_t2p_l2643_b630276fe1_0, local_t2p_l2644_0ead6f4b59_1, local_t2p_l2645_da16324bab_2, local_t2p_l2646_8ecc23b773_3, local_t2p_l2647_a934dd05c8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2647_a934dd05c8_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2648_5156f2e91c_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2648_5156f2e91c_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2648_5156f2e91c_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2648_5156f2e91c_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2647_a934dd05c8_4.get()
                                local_t2p_l2649_3240fbff18_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2649_3240fbff18_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2650_281953fed8_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2650_281953fed8_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("iban")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2651_f2b469e316_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2651_f2b469e316_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2649_3240fbff18_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2650_281953fed8_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2651_f2b469e316_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l2651_f2b469e316_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2648_5156f2e91c_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2652_4b7793be90_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2652_4b7793be90_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2652_4b7793be90_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2653_ba879553c1_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2653_ba879553c1_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2652_4b7793be90_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2653_ba879553c1_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2654_20bcddf4ad_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2654_20bcddf4ad_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2654_20bcddf4ad_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2652_4b7793be90_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2653_ba879553c1_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2646_8ecc23b773_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2647_a934dd05c8_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2655_b827e3bef0_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2655_b827e3bef0_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_79 = local_t2p_l2646_8ecc23b773_3.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("_zod")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l2656_ad7650555a_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l2656_ad7650555a_82)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_84 = "check"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        local_t2p_l2657_81f0b54e1b_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l2657_81f0b54e1b_85)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(1.0)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("(payload) => {\n        if (isValidIBAN(payload.value))\n            return;\n        payload.issues.push({\n            code: \"invalid_format\",\n            format: \"iban\",\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l2646_8ecc23b773_3.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l2647_a934dd05c8_4.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            def value_96(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_e2942c6da2(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_97 = capture0.get()
                                    value_98 = _storage._copy_e18b50ad06c684(value_97, True)
                                    value_99 = _Cell(value_98)
                                    value_100 = capture1.get()
                                    value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                                    value_102 = _Cell(value_101)
                                    return value_96(value_99, value_102)
                                return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_e2942c6da2, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_e2942c6da2), (state, capture0, capture1,))
                            value_103 = _roots.keep(value_96(value_93, value_95))
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_87, value_88, value_89, value_90, value_91, value_104)
                            _stmt_stack[-1].append(value_105)
                            local_t2p_l2658_93bafbe743_105 = value_105
                            _roots.scopes[-1].append(local_t2p_l2658_93bafbe743_105)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_107 = local_t2p_l2656_ad7650555a_82
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l2657_81f0b54e1b_85
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l2658_93bafbe743_105
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_108, value_110, value_112, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = local_t2p_l2658_93bafbe743_105
                        value_116 = value_115
                    value_117 = _roots.keep(value_116)
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f58ae8f3ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_f58ae8f3ee(state, local_t2p_l2991_8388de3926_0, local_t2p_l2992_3109e5909f_1, local_t2p_l2993_e5cea47005_2, local_t2p_l2994_cd3209d387_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f58ae8f3ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f58ae8f3ee, unit_571c9e1ba29a, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f58ae8f3ee:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f58ae8f3ee = True
    with state._heap.frame(state, (local_t2p_l2991_8388de3926_0, local_t2p_l2992_3109e5909f_1, local_t2p_l2993_e5cea47005_2, local_t2p_l2994_cd3209d387_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2994_cd3209d387_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2991_8388de3926_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2992_3109e5909f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2994_cd3209d387_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2994_cd3209d387_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_ab5f30946e(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_913678ef74 = False
def fn____npm_cache_packages_e149b34141797f1bdf_913678ef74(state, local_t2p_l3064_873c5c774d_0, local_t2p_l3065_4cc9e4b2f3_1, local_t2p_l3066_e09aba16e3_2, local_t2p_l3067_6697fd0620_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_913678ef74"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_913678ef74, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_913678ef74:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_913678ef74 = True
    with state._heap.frame(state, (local_t2p_l3064_873c5c774d_0, local_t2p_l3065_4cc9e4b2f3_1, local_t2p_l3066_e09aba16e3_2, local_t2p_l3067_6697fd0620_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3067_6697fd0620_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3064_873c5c774d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3065_4cc9e4b2f3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3067_6697fd0620_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_39e5cbdc60(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_99b5c8046a = False
def fn____npm_cache_packages_e149b34141797f1bdf_99b5c8046a(state, local_t2p_l3068_29f7341b4e_0, local_t2p_l3069_82e2dd8596_1, local_t2p_l3070_3c97677913_2, local_t2p_l3071_13aeff033f_3, local_t2p_l3072_0e774b8190_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_99b5c8046a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_99b5c8046a, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_99b5c8046a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_99b5c8046a = True
    with state._heap.frame(state, (local_t2p_l3068_29f7341b4e_0, local_t2p_l3069_82e2dd8596_1, local_t2p_l3070_3c97677913_2, local_t2p_l3071_13aeff033f_3, local_t2p_l3072_0e774b8190_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l3073_c6859974d5_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l3073_c6859974d5_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l3073_c6859974d5_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l3074_088d5522ce_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l3074_088d5522ce_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3073_c6859974d5_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l3074_088d5522ce_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l3075_6087d86eba_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l3075_6087d86eba_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l3075_6087d86eba_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l3073_c6859974d5_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l3074_088d5522ce_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l3071_13aeff033f_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l3072_0e774b8190_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l3076_2d7ffab9e3_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l3076_2d7ffab9e3_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l3071_13aeff033f_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l3077_38f4d7bd52_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l3077_38f4d7bd52_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = "parse"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l3078_560962236a_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l3078_560962236a_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(1.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("(payload) => payload")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            def value_54():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn____npm_cache_packages_e149b34141797f1bdf_913678ef74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_54()
                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_913678ef74, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_913678ef74), (state, ))
                            value_55 = _roots.keep(value_54())
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l3079_26785843ae_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l3079_26785843ae_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = local_t2p_l3077_38f4d7bd52_44
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l3078_560962236a_47
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l3079_26785843ae_57
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(True)
                            _stmt_stack[-1].append(value_65)
                            value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_60, value_62, value_64, value_65)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = local_t2p_l3079_26785843ae_57
                        value_68 = value_67
                    value_69 = _roots.keep(value_68)
            except (_Return, _Thrown) as _stmt_error:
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
                value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_70)
                return value_70
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0326a810da = False
def fn____npm_cache_packages_e149b34141797f1bdf_0326a810da(state, local_t2p_l3128_288a314170_0, local_t2p_l3129_0def057774_1, local_t2p_l3130_8f4c83a7d4_2, local_t2p_l3131_e1b3bfe0e1_3, local_t2p_l3132_f69f176201_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0326a810da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0326a810da, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0326a810da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0326a810da = True
    with state._heap.frame(state, (local_t2p_l3128_288a314170_0, local_t2p_l3129_0def057774_1, local_t2p_l3130_8f4c83a7d4_2, local_t2p_l3131_e1b3bfe0e1_3, local_t2p_l3132_f69f176201_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3128_288a314170_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3132_f69f176201_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3129_0def057774_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3130_8f4c83a7d4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3132_f69f176201_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3132_f69f176201_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_525eb9d7ec(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d7d80b1158 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d7d80b1158(state, local_t2p_l3301_3ebd075ef5_0, local_t2p_l3302_0fb35d07b8_1, local_t2p_l3303_ce5fb1c96b_2, local_t2p_l3304_8f1b7861fd_3, local_t2p_l3305_ec3a25ea52_4, local_t2p_l3306_19165e2f02_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d7d80b1158"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7d80b1158, unit_232313f05355, unit_571c9e1ba29a, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7d80b1158:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d7d80b1158 = True
    with state._heap.frame(state, (local_t2p_l3301_3ebd075ef5_0, local_t2p_l3302_0fb35d07b8_1, local_t2p_l3303_ce5fb1c96b_2, local_t2p_l3304_8f1b7861fd_3, local_t2p_l3305_ec3a25ea52_4, local_t2p_l3306_19165e2f02_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:31715")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("handleArrayResult")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(3.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function handleArrayResult(result, final, index) {\n    if (result.issues.length) {\n        final.issues.push(...util.prefixIssues(index, result.issues));\n    }\n    final.value[index] = result.value;\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4), (state, ))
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
                        value_20 = local_t2p_l3306_19165e2f02_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l3301_3ebd075ef5_0.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l3302_0fb35d07b8_1.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _roots.keep(_Vector([value_21, value_23, value_27], 3))
                        local_t2p_l3307_40083859ad_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = _roots.keep(local_t2p_l3307_40083859ad_28)
                    value_31 = value_30
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell("handleArrayResult")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_32, value_33, value_34)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e(state, local_t2p_l3453_36e3b45c01_0, local_t2p_l3454_e1ee2b0f22_1, local_t2p_l3455_4a2a5aa69a_2, local_t2p_l3456_e2f22c3609_3, local_t2p_l3457_b763ec8194_4, local_t2p_l3458_696b705923_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2e70f79e = True
    with state._heap.frame(state, (local_t2p_l3453_36e3b45c01_0, local_t2p_l3454_e1ee2b0f22_1, local_t2p_l3455_4a2a5aa69a_2, local_t2p_l3456_e2f22c3609_3, local_t2p_l3457_b763ec8194_4, local_t2p_l3458_696b705923_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("newSh")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l3459_74a0134125_9 = value_9
                _roots.scopes[-1].append(local_t2p_l3459_74a0134125_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l3459_74a0134125_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_13 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l3460_6f95e04e75_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l3460_6f95e04e75_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l3460_6f95e04e75_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l3454_e1ee2b0f22_1.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_16, value_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l3460_6f95e04e75_13
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_26 = _Cell("Object")
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(True)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l3461_0318d228cb_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l3461_0318d228cb_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l3461_0318d228cb_28
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = "defineProperty"
                        value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_31, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l3462_c8c926eca0_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l3462_c8c926eca0_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l3461_0318d228cb_28
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = local_t2p_l3462_c8c926eca0_35
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_38, value_40)
                        _stmt_stack[-1].append(value_41)
                        local_t2p_l3463_1e9ec76b6c_41 = value_41
                        _roots.scopes[-1].append(local_t2p_l3463_1e9ec76b6c_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = local_t2p_l3463_1e9ec76b6c_41
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l3461_0318d228cb_28
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = local_t2p_l3462_c8c926eca0_35
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = local_t2p_l3453_36e3b45c01_0.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = "shape"
                            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l3464_8349e618b6_54 = value_54
                                    _roots.scopes[-1].append(local_t2p_l3464_8349e618b6_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_56 = local_t2p_l3464_8349e618b6_54
                                    value_57 = _Cell(value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell("value")
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = local_t2p_l3459_74a0134125_9
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_57, value_58, value_62)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_64 = local_t2p_l3464_8349e618b6_54
                                value_65 = value_64
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _roots.keep(_Vector([value_50, value_53, value_66], 3))
                            local_t2p_l3465_85793c6c64_67 = _roots.bind(_Cell(value_67))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = _roots.keep(local_t2p_l3465_85793c6c64_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_44, value_46, value_48, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_74 = local_t2p_l3455_4a2a5aa69a_2.get()
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l3466_787f682176_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l3466_787f682176_76)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_78 = "raw"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                        local_t2p_l3467_f6af81faf5_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l3467_f6af81faf5_79)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_81 = local_t2p_l3459_74a0134125_9
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                            _stmt_stack[-1].append(value_83)
                            local_t2p_l3468_40c44088df_83 = value_83
                            _roots.scopes[-1].append(local_t2p_l3468_40c44088df_83)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_85 = local_t2p_l3466_787f682176_76
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l3467_f6af81faf5_79
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = local_t2p_l3468_40c44088df_83
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_86, value_88, value_90, value_91)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_93 = local_t2p_l3468_40c44088df_83
                        value_94 = value_93
                    value_95 = _roots.keep(value_94)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_96 = local_t2p_l3459_74a0134125_9
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                _stmt_stack[-1].append(value_98)
                _roots.operands[0].append(value_98)
                return value_98
            except (_Return, _Thrown) as _stmt_error:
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
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_99)
                return value_99
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd(state, local_t2p_l3555_e1c9dee67b_0, local_t2p_l3556_609aa072bd_1, local_t2p_l3557_9f20ba3c7f_2, local_t2p_l3558_f02ceb81fd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1a19e96dd = True
    with state._heap.frame(state, (local_t2p_l3555_e1c9dee67b_0, local_t2p_l3556_609aa072bd_1, local_t2p_l3557_9f20ba3c7f_2, local_t2p_l3558_f02ceb81fd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3556_609aa072bd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3555_e1c9dee67b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(5.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l3558_f02ceb81fd_3.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(6.0)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_e59f599b61(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212(state, local_t2p_l3964_990294b1eb_0, local_t2p_l3965_c874aba7df_1, local_t2p_l3966_f57b819e72_2, local_t2p_l3967_1706607112_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212 = True
    with state._heap.frame(state, (local_t2p_l3964_990294b1eb_0, local_t2p_l3965_c874aba7df_1, local_t2p_l3966_f57b819e72_2, local_t2p_l3967_1706607112_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3967_1706607112_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3964_990294b1eb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3965_c874aba7df_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3967_1706607112_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_ece87bddbd(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55f2e803f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55f2e803f3(state, local_t2p_l4057_35ee98e49d_0, local_t2p_l4058_cfe44d823d_1, local_t2p_l4059_9db3ad12ef_2, local_t2p_l4060_46f81bb8cd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55f2e803f3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55f2e803f3, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55f2e803f3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55f2e803f3 = True
    with state._heap.frame(state, (local_t2p_l4057_35ee98e49d_0, local_t2p_l4058_cfe44d823d_1, local_t2p_l4059_9db3ad12ef_2, local_t2p_l4060_46f81bb8cd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4060_46f81bb8cd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_zod")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("pattern")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_acea7a257d = False
def fn____npm_cache_packages_e149b34141797f1bdf_acea7a257d(state, local_t2p_l4200_dc48b5a89f_0, local_t2p_l4201_3d7a34f2fb_1, local_t2p_l4202_8dcf1794ad_2, local_t2p_l4203_cdc76169cd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_acea7a257d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_acea7a257d, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_acea7a257d:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_acea7a257d = True
    with state._heap.frame(state, (local_t2p_l4200_dc48b5a89f_0, local_t2p_l4201_3d7a34f2fb_1, local_t2p_l4202_8dcf1794ad_2, local_t2p_l4203_cdc76169cd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4203_cdc76169cd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4200_dc48b5a89f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4201_3d7a34f2fb_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4203_cdc76169cd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4203_cdc76169cd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_19fae01045(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a5fcaa221 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a5fcaa221(state, local_t2p_l4304_86f08bc0e3_0, local_t2p_l4305_3b4d08c942_1, local_t2p_l4306_2a80341208_2, local_t2p_l4307_437e88982c_3, local_t2p_l4308_d3d6beabab_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a5fcaa221"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a5fcaa221, unit_232313f05355, unit_4d89f1d7a209, unit_571c9e1ba29a, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a5fcaa221:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a5fcaa221 = True
    with state._heap.frame(state, (local_t2p_l4304_86f08bc0e3_0, local_t2p_l4305_3b4d08c942_1, local_t2p_l4306_2a80341208_2, local_t2p_l4307_437e88982c_3, local_t2p_l4308_d3d6beabab_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("first")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l4309_e1aa11c7e6_8 = value_8
                _roots.scopes[-1].append(local_t2p_l4309_e1aa11c7e6_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_99733d6015.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("$ZodUnion")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l4310_dac793c51a_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l4310_dac793c51a_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l4310_dac793c51a_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "init"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l4311_48b617a487_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l4311_48b617a487_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l4310_dac793c51a_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l4311_48b617a487_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l4312_a46070ef31_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l4312_a46070ef31_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l4312_a46070ef31_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4310_dac793c51a_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l4311_48b617a487_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l4307_437e88982c_3.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l4308_d3d6beabab_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l4313_6f09dfef19_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l4313_6f09dfef19_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_45 = local_t2p_l4308_d3d6beabab_4.get()
                        local_t2p_l4314_d9cd71c613_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l4314_d9cd71c613_45)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_47 = "inclusive"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        local_t2p_l4315_95ac4f011e_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l4315_95ac4f011e_48)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_50 = False
                            value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                            local_t2p_l4316_7ef57c711d_51 = value_51
                            _roots.scopes[-1].append(local_t2p_l4316_7ef57c711d_51)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l4314_d9cd71c613_45
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l4315_95ac4f011e_48
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l4316_7ef57c711d_51
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(True)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_54, value_56, value_58, value_59)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_61 = local_t2p_l4316_7ef57c711d_51
                        value_62 = value_61
                    value_63 = _roots.keep(value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l4309_e1aa11c7e6_8
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = local_t2p_l4308_d3d6beabab_4.get()
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("options")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell("length")
                _stmt_stack[-1].append(value_71)
                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = 1.0
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_73, value_76)
                value_78 = value_77
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_80)
                if value_81:
                    value_83 = local_t2p_l4308_d3d6beabab_4.get()
                    _stmt_stack[-1].append(value_83)
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = _Cell("options")
                    _stmt_stack[-1].append(value_85)
                    value_86 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_84, value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = 0.0
                    value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                    _stmt_stack[-1].append(value_89)
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_87, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell("_zod")
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell("run")
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_82 = value_97
                else:
                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_98)
                    value_82 = value_98
                value_99 = _Cell(value_82)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_101 = local_t2p_l4307_437e88982c_3.get()
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell("_zod")
                        _stmt_stack[-1].append(value_103)
                        value_104 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_102, value_103)
                        _stmt_stack[-1].append(value_104)
                        local_t2p_l4317_66468745b5_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l4317_66468745b5_104)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_106 = "parse"
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                        local_t2p_l4318_9d92ce6339_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l4318_9d92ce6339_107)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_109 = _Cell("")
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(2.0)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell("(payload, ctx) => {\n        if (first) {\n            return first(payload, ctx);\n        }\n        let async = false;\n        const results = [];\n        for (const option of def.options) {\n            const result = option._zod.run({\n                value: payload.value,\n                issues: [],\n            }, ctx);\n            if (result instanceof Promise) {\n                results.push(result);\n                async = true;\n            }\n            else {\n                results.push(result);\n            }\n        }\n        if (!async)\n            return handleExclusiveUnionResults(results, payload, inst, ctx);\n        return Promise.all(results).then((results) => {\n            return handleExclusiveUnionResults(results, payload, inst, ctx);\n        });\n    }")
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(False)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l4307_437e88982c_3.get()
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l4308_d3d6beabab_4.get()
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = local_t2p_l4309_e1aa11c7e6_8
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            def value_120(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_121 = capture0.get()
                                    value_122 = _storage._copy_e18b50ad06c684(value_121, True)
                                    value_123 = _Cell(value_122)
                                    value_124 = capture1.get()
                                    value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                    value_126 = _Cell(value_125)
                                    value_127 = capture2.get()
                                    value_128 = _Cell(value_127)
                                    return value_120(value_123, value_126, value_128)
                                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a), (state, capture0, capture1, capture2,))
                            value_129 = _roots.keep(value_120(value_115, value_117, value_119))
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_109, value_110, value_111, value_112, value_113, value_130)
                            _stmt_stack[-1].append(value_131)
                            local_t2p_l4319_cc14708586_131 = value_131
                            _roots.scopes[-1].append(local_t2p_l4319_cc14708586_131)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_133 = local_t2p_l4317_66468745b5_104
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l4318_9d92ce6339_107
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = local_t2p_l4319_cc14708586_131
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(True)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_134, value_136, value_138, value_139)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_141 = local_t2p_l4319_cc14708586_131
                        value_142 = value_141
                    value_143 = _roots.keep(value_142)
            except (_Return, _Thrown) as _stmt_error:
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
                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_144)
                return value_144
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446(state, local_t2p_l4328_fa8c40996a_0, local_t2p_l4329_4d69d6f241_1, local_t2p_l4330_20a0f63e1a_2, local_t2p_l4331_935fde7894_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0a4368b446 = True
    with state._heap.frame(state, (local_t2p_l4328_fa8c40996a_0, local_t2p_l4329_4d69d6f241_1, local_t2p_l4330_20a0f63e1a_2, local_t2p_l4331_935fde7894_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("propValues")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4332_0829010def_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("undefinedCount")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l4333_0d107f8b4b_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l4332_0829010def_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l4334_786f59896d_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l4334_786f59896d_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = local_t2p_l4334_786f59896d_15
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = local_t2p_l4333_0d107f8b4b_11.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = 0.0
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_22, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_27 = local_t2p_l4331_935fde7894_3.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("def")
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell("options")
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l4335_19ab2afd94_35 = _roots.bind(_Cell(value_35))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_37 = local_t2p_l4335_19ab2afd94_35.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell(0.0)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_38, value_39)
                        local_t2p_l4336_ea826434d8_40 = value_40
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_42 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_44 = local_t2p_l4336_ea826434d8_40
                                            value_45 = value_44 >= 0.0
                                            value_46 = value_45
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_46:
                                            break
                                        try:
                                            def value_47():
                                                nonlocal local_t2p_l4336_ea826434d8_40
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_48 = local_t2p_l4335_19ab2afd94_35.get()
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell(value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = local_t2p_l4336_ea826434d8_40
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_49, value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        local_t2p_l4337_9eb41f09ce_52 = value_52
                                                        _roots.scopes[-1].append(local_t2p_l4337_9eb41f09ce_52)
                                                    with _roots.heap.statement_context:
                                                        value_54 = _Cell("pv")
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _Cell(False)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_54, value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        local_t2p_l4338_d51f62dc48_56 = value_56
                                                        _roots.scopes[-1].append(local_t2p_l4338_d51f62dc48_56)
                                                    with _roots.heap.statement_context:
                                                        value_58 = local_t2p_l4338_d51f62dc48_56
                                                        value_59 = _Cell(value_58)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = local_t2p_l4337_9eb41f09ce_52
                                                        value_61 = _Cell(value_60)
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = _Cell("_zod")
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_61, value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = _Cell(value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell("propValues")
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_59, value_67)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_69 = local_t2p_l4338_d51f62dc48_56
                                                                value_70 = _Cell(value_69)
                                                                _stmt_stack[-1].append(value_70)
                                                                value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = _Cell(value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_72)
                                                                value_74 = not (value_73)
                                                                value_75 = value_74
                                                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_75,))
                                                                _stmt_stack[-1].append(value_76)
                                                                local_t2p_l4339_a76bcf148f_76 = value_76
                                                                _roots.scopes[-1].append(local_t2p_l4339_a76bcf148f_76)
                                                            value_78 = local_t2p_l4339_a76bcf148f_76
                                                            value_79 = _Cell(value_78)
                                                            _stmt_stack[-1].append(value_79)
                                                            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                                                            if value_80:
                                                                value_82 = local_t2p_l4339_a76bcf148f_76
                                                                value_81 = value_82
                                                            else:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_83 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_83)
                                                                        value_84 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_84)
                                                                        value_85 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_83, value_84)
                                                                        _stmt_stack[-1].append(value_85)
                                                                        local_t2p_l4340_f1f0a701ad_85 = value_85
                                                                        _roots.scopes[-1].append(local_t2p_l4340_f1f0a701ad_85)
                                                                    with _roots.heap.statement_context:
                                                                        value_87 = local_t2p_l4340_f1f0a701ad_85
                                                                        value_88 = _Cell(value_87)
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = "keys"
                                                                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_89,))
                                                                        _stmt_stack[-1].append(value_90)
                                                                        value_91 = _Cell(value_90)
                                                                        _stmt_stack[-1].append(value_91)
                                                                        value_92 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_88, value_91)
                                                                        _stmt_stack[-1].append(value_92)
                                                                        local_t2p_l4341_10865d4261_92 = value_92
                                                                        _roots.scopes[-1].append(local_t2p_l4341_10865d4261_92)
                                                                    with _roots.heap.statement_context:
                                                                        value_94 = local_t2p_l4340_f1f0a701ad_85
                                                                        value_95 = _Cell(value_94)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = local_t2p_l4341_10865d4261_92
                                                                        value_97 = _Cell(value_96)
                                                                        _stmt_stack[-1].append(value_97)
                                                                        value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_95, value_97)
                                                                        _stmt_stack[-1].append(value_98)
                                                                        local_t2p_l4342_5c002719ae_98 = value_98
                                                                        _roots.scopes[-1].append(local_t2p_l4342_5c002719ae_98)
                                                                    value_100 = local_t2p_l4342_5c002719ae_98
                                                                    value_101 = _Cell(value_100)
                                                                    _stmt_stack[-1].append(value_101)
                                                                    value_102 = local_t2p_l4340_f1f0a701ad_85
                                                                    value_103 = _Cell(value_102)
                                                                    _stmt_stack[-1].append(value_103)
                                                                    value_104 = local_t2p_l4341_10865d4261_92
                                                                    value_105 = _Cell(value_104)
                                                                    _stmt_stack[-1].append(value_105)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_106 = local_t2p_l4338_d51f62dc48_56
                                                                            value_107 = _Cell(value_106)
                                                                            _stmt_stack[-1].append(value_107)
                                                                            value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                                                                            _stmt_stack[-1].append(value_108)
                                                                            value_109 = _Cell(value_108)
                                                                            _stmt_stack[-1].append(value_109)
                                                                            value_110 = _roots.keep(_Vector([value_109], 1))
                                                                            local_t2p_l4343_330fc9791c_110 = _roots.bind(_Cell(value_110))
                                                                        value_112 = _roots.keep(local_t2p_l4343_330fc9791c_110)
                                                                        value_113 = value_112
                                                                    value_114 = _Cell(value_113)
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_101, value_103, value_105, value_114)
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = value_115
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = _Cell("length")
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = _Cell(value_119)
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = 0.0
                                                                value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_121,))
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = _Cell(value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_120, value_123)
                                                                value_125 = value_124
                                                                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_125,))
                                                                _stmt_stack[-1].append(value_126)
                                                                value_81 = value_126
                                                            value_127 = _roots.keep(value_81)
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_128)
                                                        if value_129:
                                                            with _roots.heap.statement_context:
                                                                value_130 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = _Cell(True)
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_130, value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell(value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_134 = "Invalid discriminated union option at index \""
                                                                        value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                                                                        _stmt_stack[-1].append(value_135)
                                                                        value_136 = _Cell(value_135)
                                                                        _stmt_stack[-1].append(value_136)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_137 = local_t2p_l4331_935fde7894_3.get()
                                                                                _stmt_stack[-1].append(value_137)
                                                                                value_138 = _Cell(value_137)
                                                                                _stmt_stack[-1].append(value_138)
                                                                                value_139 = _Cell("def")
                                                                                _stmt_stack[-1].append(value_139)
                                                                                value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_139)
                                                                                _stmt_stack[-1].append(value_140)
                                                                                value_141 = _Cell(value_140)
                                                                                _stmt_stack[-1].append(value_141)
                                                                                value_142 = _Cell("options")
                                                                                _stmt_stack[-1].append(value_142)
                                                                                value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                                                                                _stmt_stack[-1].append(value_143)
                                                                                local_t2p_l4344_f58ade77d7_143 = value_143
                                                                                _roots.scopes[-1].append(local_t2p_l4344_f58ade77d7_143)
                                                                            with _roots.heap.statement_context:
                                                                                value_145 = local_t2p_l4344_f58ade77d7_143
                                                                                value_146 = _Cell(value_145)
                                                                                _stmt_stack[-1].append(value_146)
                                                                                value_147 = "indexOf"
                                                                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                                                                _stmt_stack[-1].append(value_148)
                                                                                value_149 = _Cell(value_148)
                                                                                _stmt_stack[-1].append(value_149)
                                                                                value_150 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_146, value_149)
                                                                                _stmt_stack[-1].append(value_150)
                                                                                local_t2p_l4345_a9096d26d2_150 = value_150
                                                                                _roots.scopes[-1].append(local_t2p_l4345_a9096d26d2_150)
                                                                            with _roots.heap.statement_context:
                                                                                value_152 = local_t2p_l4344_f58ade77d7_143
                                                                                value_153 = _Cell(value_152)
                                                                                _stmt_stack[-1].append(value_153)
                                                                                value_154 = local_t2p_l4345_a9096d26d2_150
                                                                                value_155 = _Cell(value_154)
                                                                                _stmt_stack[-1].append(value_155)
                                                                                value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_153, value_155)
                                                                                _stmt_stack[-1].append(value_156)
                                                                                local_t2p_l4346_a752d5c676_156 = value_156
                                                                                _roots.scopes[-1].append(local_t2p_l4346_a752d5c676_156)
                                                                            value_158 = local_t2p_l4346_a752d5c676_156
                                                                            value_159 = _Cell(value_158)
                                                                            _stmt_stack[-1].append(value_159)
                                                                            value_160 = local_t2p_l4344_f58ade77d7_143
                                                                            value_161 = _Cell(value_160)
                                                                            _stmt_stack[-1].append(value_161)
                                                                            value_162 = local_t2p_l4345_a9096d26d2_150
                                                                            value_163 = _Cell(value_162)
                                                                            _stmt_stack[-1].append(value_163)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_164 = local_t2p_l4337_9eb41f09ce_52
                                                                                    value_165 = _Cell(value_164)
                                                                                    value_166 = _Vector([value_165], 1)
                                                                                    local_t2p_l4347_62edc0081d_166 = _roots.bind(_Cell(value_166))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_168 = _roots.keep(local_t2p_l4347_62edc0081d_166)
                                                                                value_169 = value_168
                                                                            value_170 = _Cell(value_169)
                                                                            _stmt_stack[-1].append(value_170)
                                                                            value_171 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_159, value_161, value_163, value_170)
                                                                            _stmt_stack[-1].append(value_171)
                                                                            value_172 = value_171
                                                                        value_173 = _Cell(value_172)
                                                                        _stmt_stack[-1].append(value_173)
                                                                        value_174 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_173)
                                                                        _stmt_stack[-1].append(value_174)
                                                                        value_175 = _Cell(value_174)
                                                                        _stmt_stack[-1].append(value_175)
                                                                        value_176 = "\""
                                                                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                                                        _stmt_stack[-1].append(value_177)
                                                                        value_178 = _Cell(value_177)
                                                                        _stmt_stack[-1].append(value_178)
                                                                        value_179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_175, value_178)
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = _Cell(value_179)
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_136, value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        value_182 = _Cell(value_181)
                                                                        _stmt_stack[-1].append(value_182)
                                                                        value_183 = _roots.keep(_Vector([value_182], 1))
                                                                        local_t2p_l4348_f56d93a151_183 = _roots.bind(_Cell(value_183))
                                                                    value_185 = _roots.keep(local_t2p_l4348_f56d93a151_183)
                                                                    value_186 = value_185
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_133, value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_188, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_189 = local_t2p_l4338_d51f62dc48_56
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = _Cell(value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = local_t2p_l4331_935fde7894_3.get()
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = _Cell(value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = _Cell("def")
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                                                                _stmt_stack[-1].append(value_196)
                                                                value_197 = _Cell(value_196)
                                                                _stmt_stack[-1].append(value_197)
                                                                value_198 = _Cell("discriminator")
                                                                _stmt_stack[-1].append(value_198)
                                                                value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = _Cell(value_199)
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_192, value_200)
                                                                _stmt_stack[-1].append(value_201)
                                                                local_t2p_l4349_47820b002c_201 = value_201
                                                                _roots.scopes[-1].append(local_t2p_l4349_47820b002c_201)
                                                            value_203 = local_t2p_l4349_47820b002c_201
                                                            value_204 = value_203.tag
                                                            value_205 = value_204 == 0
                                                            value_206 = value_205
                                                            if not value_205:
                                                                value_207 = local_t2p_l4349_47820b002c_201
                                                                value_208 = value_207.tag
                                                                value_209 = value_208 == 1
                                                                value_206 = value_209
                                                            if value_206:
                                                                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_211)
                                                                value_210 = value_211
                                                            else:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_212 = local_t2p_l4349_47820b002c_201
                                                                        local_t2p_l4350_b24e8bbbd6_212 = value_212
                                                                        _roots.scopes[-1].append(local_t2p_l4350_b24e8bbbd6_212)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_214 = local_t2p_l4350_b24e8bbbd6_212
                                                                        value_215 = _Cell(value_214)
                                                                        _stmt_stack[-1].append(value_215)
                                                                        value_216 = "has"
                                                                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                                                        _stmt_stack[-1].append(value_217)
                                                                        value_218 = _Cell(value_217)
                                                                        _stmt_stack[-1].append(value_218)
                                                                        value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_215, value_218)
                                                                        _stmt_stack[-1].append(value_219)
                                                                        local_t2p_l4351_a95e97438c_219 = value_219
                                                                        _roots.scopes[-1].append(local_t2p_l4351_a95e97438c_219)
                                                                    with _roots.heap.statement_context:
                                                                        value_221 = local_t2p_l4350_b24e8bbbd6_212
                                                                        value_222 = _Cell(value_221)
                                                                        _stmt_stack[-1].append(value_222)
                                                                        value_223 = local_t2p_l4351_a95e97438c_219
                                                                        value_224 = _Cell(value_223)
                                                                        _stmt_stack[-1].append(value_224)
                                                                        value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_222, value_224)
                                                                        _stmt_stack[-1].append(value_225)
                                                                        local_t2p_l4352_ffaff7ad9d_225 = value_225
                                                                        _roots.scopes[-1].append(local_t2p_l4352_ffaff7ad9d_225)
                                                                    value_227 = local_t2p_l4352_ffaff7ad9d_225
                                                                    value_228 = _Cell(value_227)
                                                                    _stmt_stack[-1].append(value_228)
                                                                    value_229 = local_t2p_l4350_b24e8bbbd6_212
                                                                    value_230 = _Cell(value_229)
                                                                    _stmt_stack[-1].append(value_230)
                                                                    value_231 = local_t2p_l4351_a95e97438c_219
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_233 = _Cell("undefined")
                                                                            _stmt_stack[-1].append(value_233)
                                                                            value_234 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_233, value_234)
                                                                            _stmt_stack[-1].append(value_235)
                                                                            value_236 = _Cell(value_235)
                                                                            _stmt_stack[-1].append(value_236)
                                                                            value_237 = _roots.keep(_Vector([value_236], 1))
                                                                            local_t2p_l4353_e874e62071_237 = _roots.bind(_Cell(value_237))
                                                                        value_239 = _roots.keep(local_t2p_l4353_e874e62071_237)
                                                                        value_240 = value_239
                                                                    value_241 = _Cell(value_240)
                                                                    _stmt_stack[-1].append(value_241)
                                                                    value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_228, value_230, value_232, value_241)
                                                                    _stmt_stack[-1].append(value_242)
                                                                    value_243 = value_242
                                                                value_210 = value_243
                                                            value_244 = _roots.keep(value_210)
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_245)
                                                        if value_246:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_247 = local_t2p_l4333_0d107f8b4b_11.get()
                                                                        _stmt_stack[-1].append(value_247)
                                                                        value_248 = _Cell(value_247)
                                                                        _stmt_stack[-1].append(value_248)
                                                                        value_249 = _Cell("undefinedCount")
                                                                        _stmt_stack[-1].append(value_249)
                                                                        value_250 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_248, value_249)
                                                                        _stmt_stack[-1].append(value_250)
                                                                        value_251 = _Cell(value_250)
                                                                        _stmt_stack[-1].append(value_251)
                                                                        value_252 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_251)
                                                                        _stmt_stack[-1].append(value_252)
                                                                        local_t2p_l4354_3adce3c0e7_252 = value_252
                                                                        _roots.scopes[-1].append(local_t2p_l4354_3adce3c0e7_252)
                                                                    with _roots.heap.statement_context:
                                                                        value_254 = local_t2p_l4354_3adce3c0e7_252
                                                                        value_255 = _Cell(value_254)
                                                                        _stmt_stack[-1].append(value_255)
                                                                        value_256 = _Cell(1.0)
                                                                        _stmt_stack[-1].append(value_256)
                                                                        value_257 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_255, value_256)
                                                                        _stmt_stack[-1].append(value_257)
                                                                        local_t2p_l4355_6722a799b8_257 = value_257
                                                                        _roots.scopes[-1].append(local_t2p_l4355_6722a799b8_257)
                                                                    with _roots.heap.statement_context:
                                                                        value_259 = local_t2p_l4333_0d107f8b4b_11.get()
                                                                        _stmt_stack[-1].append(value_259)
                                                                        value_260 = _Cell(value_259)
                                                                        _stmt_stack[-1].append(value_260)
                                                                        value_261 = local_t2p_l4355_6722a799b8_257
                                                                        value_262 = _Cell(value_261)
                                                                        _stmt_stack[-1].append(value_262)
                                                                        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_260, value_262)
                                                                    value_264 = local_t2p_l4354_3adce3c0e7_252
                                                                    value_265 = value_264
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_266 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_266)
                                                                        value_267 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_267)
                                                                        value_268 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_266, value_267)
                                                                        _stmt_stack[-1].append(value_268)
                                                                        local_t2p_l4356_179738b0be_268 = value_268
                                                                        _roots.scopes[-1].append(local_t2p_l4356_179738b0be_268)
                                                                    with _roots.heap.statement_context:
                                                                        value_270 = local_t2p_l4356_179738b0be_268
                                                                        value_271 = _Cell(value_270)
                                                                        _stmt_stack[-1].append(value_271)
                                                                        value_272 = "entries"
                                                                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                                                        _stmt_stack[-1].append(value_273)
                                                                        value_274 = _Cell(value_273)
                                                                        _stmt_stack[-1].append(value_274)
                                                                        value_275 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_271, value_274)
                                                                        _stmt_stack[-1].append(value_275)
                                                                        local_t2p_l4357_784cea7dc8_275 = value_275
                                                                        _roots.scopes[-1].append(local_t2p_l4357_784cea7dc8_275)
                                                                    with _roots.heap.statement_context:
                                                                        value_277 = local_t2p_l4356_179738b0be_268
                                                                        value_278 = _Cell(value_277)
                                                                        _stmt_stack[-1].append(value_278)
                                                                        value_279 = local_t2p_l4357_784cea7dc8_275
                                                                        value_280 = _Cell(value_279)
                                                                        _stmt_stack[-1].append(value_280)
                                                                        value_281 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_278, value_280)
                                                                        _stmt_stack[-1].append(value_281)
                                                                        local_t2p_l4358_a47eb8db5c_281 = value_281
                                                                        _roots.scopes[-1].append(local_t2p_l4358_a47eb8db5c_281)
                                                                    value_283 = local_t2p_l4358_a47eb8db5c_281
                                                                    value_284 = _Cell(value_283)
                                                                    _stmt_stack[-1].append(value_284)
                                                                    value_285 = local_t2p_l4356_179738b0be_268
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = local_t2p_l4357_784cea7dc8_275
                                                                    value_288 = _Cell(value_287)
                                                                    _stmt_stack[-1].append(value_288)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_289 = local_t2p_l4338_d51f62dc48_56
                                                                            value_290 = _Cell(value_289)
                                                                            _stmt_stack[-1].append(value_290)
                                                                            value_291 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_290)
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = _Cell(value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            value_293 = _roots.keep(_Vector([value_292], 1))
                                                                            local_t2p_l4359_5eb4276d7b_293 = _roots.bind(_Cell(value_293))
                                                                        value_295 = _roots.keep(local_t2p_l4359_5eb4276d7b_293)
                                                                        value_296 = value_295
                                                                    value_297 = _Cell(value_296)
                                                                    _stmt_stack[-1].append(value_297)
                                                                    value_298 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_284, value_286, value_288, value_297)
                                                                    _stmt_stack[-1].append(value_298)
                                                                    value_299 = value_298
                                                                value_300 = _Cell(value_299)
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                local_t2p_l4360_217da523b2_301 = _roots.bind(_Cell(value_301))
                                                            with _roots.heap.statement_context:
                                                                value_303 = local_t2p_l4360_217da523b2_301.get()
                                                                _stmt_stack[-1].append(value_303)
                                                                value_304 = _Cell(value_303)
                                                                _stmt_stack[-1].append(value_304)
                                                                value_305 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_305)
                                                                value_306 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_304, value_305)
                                                                local_t2p_l4361_0f7ae1c850_306 = value_306
                                                            with _roots.heap.statement_context:
                                                                value_308 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_310 = local_t2p_l4361_0f7ae1c850_306
                                                                                    value_311 = value_310 >= 0.0
                                                                                    value_312 = value_311
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_312:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_313 = local_t2p_l4360_217da523b2_301.get()
                                                                                            _stmt_stack[-1].append(value_313)
                                                                                            value_314 = _Cell(value_313)
                                                                                            _stmt_stack[-1].append(value_314)
                                                                                            value_315 = local_t2p_l4361_0f7ae1c850_306
                                                                                            value_316 = _Cell(value_315)
                                                                                            _stmt_stack[-1].append(value_316)
                                                                                            value_317 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_314, value_316)
                                                                                            _stmt_stack[-1].append(value_317)
                                                                                            value_318 = _Cell(value_317)
                                                                                            _stmt_stack[-1].append(value_318)
                                                                                            value_319 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_318)
                                                                                            _stmt_stack[-1].append(value_319)
                                                                                            local_t2p_l4362_e11180e598_319 = _roots.bind(_Cell(value_319))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_321():
                                                                                                nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        local_t2p_l4363_77fc7a9483_321 = _roots.bind(_Cell(None, False))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_323 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_325 = local_t2p_l4362_e11180e598_319.get()
                                                                                                                    _stmt_stack[-1].append(value_325)
                                                                                                                    value_326 = _Cell(value_325)
                                                                                                                    _stmt_stack[-1].append(value_326)
                                                                                                                    value_327 = _Cell(0.0)
                                                                                                                    _stmt_stack[-1].append(value_327)
                                                                                                                    value_328 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_326, value_327)
                                                                                                                    _stmt_stack[-1].append(value_328)
                                                                                                                    value_329 = _Cell(value_328)
                                                                                                                    _stmt_stack[-1].append(value_329)
                                                                                                                    value_330 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_329)
                                                                                                                    local_t2p_l4363_77fc7a9483_321.value = value_330
                                                                                                            except _Thrown as value_324:
                                                                                                                if value_324.type_key == "_exception_e18b50ad06c684":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l4364_4f27da44be_330 = _roots.bind(_Cell(value_324.value))
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_332 = None
                                                                                                                            try:
                                                                                                                                try:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_334 = None
                                                                                                                                        try:
                                                                                                                                            try:
                                                                                                                                                def value_336():
                                                                                                                                                    nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_337 = local_t2p_l4362_e11180e598_319.get()
                                                                                                                                                        _stmt_stack[-1].append(value_337)
                                                                                                                                                        value_338 = _Cell(value_337)
                                                                                                                                                        _stmt_stack[-1].append(value_338)
                                                                                                                                                        value_339 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_338)
                                                                                                                                                value_336()
                                                                                                                                            except _Thrown as value_335:
                                                                                                                                                if value_335.type_key == "_exception_e18b50ad06c684":
                                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                                        local_t2p_l4365_e0c37aaae7_339 = _roots.bind(_Cell(value_335.value))
                                                                                                                                                else:
                                                                                                                                                    raise
                                                                                                                                        except BaseException as value_335:
                                                                                                                                            value_334 = value_335
                                                                                                                                        if not isinstance(value_334, (_Exit, _Abort)):
                                                                                                                                            try:
                                                                                                                                                with _Unwinding(state, value_334):
                                                                                                                                                    pass
                                                                                                                                            except BaseException as value_335:
                                                                                                                                                value_334 = value_335
                                                                                                                                        if value_334 is not None:
                                                                                                                                            raise value_334
                                                                                                                                except _Thrown as value_333:
                                                                                                                                    if value_333.type_key == "_exception_e18b50ad06c684":
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            local_t2p_l4366_c156d70470_340 = _roots.bind(_Cell(value_333.value))
                                                                                                                                    else:
                                                                                                                                        raise
                                                                                                                            except BaseException as value_333:
                                                                                                                                value_332 = value_333
                                                                                                                            if not isinstance(value_332, (_Exit, _Abort)):
                                                                                                                                try:
                                                                                                                                    with _Unwinding(state, value_332):
                                                                                                                                        pass
                                                                                                                                except BaseException as value_333:
                                                                                                                                    value_332 = value_333
                                                                                                                            if value_332 is not None:
                                                                                                                                raise value_332
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_342 = local_t2p_l4364_4f27da44be_330.get()
                                                                                                                            _stmt_stack[-1].append(value_342)
                                                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_342, True)
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_324:
                                                                                                            value_323 = value_324
                                                                                                        if not isinstance(value_323, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_323):
                                                                                                                    pass
                                                                                                            except BaseException as value_324:
                                                                                                                value_323 = value_324
                                                                                                        if value_323 is not None:
                                                                                                            raise value_323
                                                                                                    value_343 = local_t2p_l4363_77fc7a9483_321.get()
                                                                                                    value_344 = _roots.keep(value_343)
                                                                                                return value_344
                                                                                            value_345 = _roots.keep(value_321())
                                                                                            local_t2p_l4367_2e028d1c01_345 = value_345
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_347():
                                                                                                nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306, local_t2p_l4367_2e028d1c01_345
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        local_t2p_l4368_ff458be6b8_347 = _roots.bind(_Cell(None, False))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_349 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_351 = local_t2p_l4362_e11180e598_319.get()
                                                                                                                    _stmt_stack[-1].append(value_351)
                                                                                                                    value_352 = _Cell(value_351)
                                                                                                                    _stmt_stack[-1].append(value_352)
                                                                                                                    value_353 = _Cell(1.0)
                                                                                                                    _stmt_stack[-1].append(value_353)
                                                                                                                    value_354 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_352, value_353)
                                                                                                                    _stmt_stack[-1].append(value_354)
                                                                                                                    local_t2p_l4368_ff458be6b8_347.value = value_354
                                                                                                            except _Thrown as value_350:
                                                                                                                if value_350.type_key == "_exception_e18b50ad06c684":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l4369_10b889d5c3_354 = _roots.bind(_Cell(value_350.value))
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_356 = None
                                                                                                                            try:
                                                                                                                                try:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_358 = None
                                                                                                                                        try:
                                                                                                                                            try:
                                                                                                                                                def value_360():
                                                                                                                                                    nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306, local_t2p_l4367_2e028d1c01_345
                                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                                        value_361 = local_t2p_l4362_e11180e598_319.get()
                                                                                                                                                        _stmt_stack[-1].append(value_361)
                                                                                                                                                        value_362 = _Cell(value_361)
                                                                                                                                                        _stmt_stack[-1].append(value_362)
                                                                                                                                                        value_363 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_362)
                                                                                                                                                value_360()
                                                                                                                                            except _Thrown as value_359:
                                                                                                                                                if value_359.type_key == "_exception_e18b50ad06c684":
                                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                                        local_t2p_l4370_1982171ee0_363 = _roots.bind(_Cell(value_359.value))
                                                                                                                                                else:
                                                                                                                                                    raise
                                                                                                                                        except BaseException as value_359:
                                                                                                                                            value_358 = value_359
                                                                                                                                        if not isinstance(value_358, (_Exit, _Abort)):
                                                                                                                                            try:
                                                                                                                                                with _Unwinding(state, value_358):
                                                                                                                                                    pass
                                                                                                                                            except BaseException as value_359:
                                                                                                                                                value_358 = value_359
                                                                                                                                        if value_358 is not None:
                                                                                                                                            raise value_358
                                                                                                                                except _Thrown as value_357:
                                                                                                                                    if value_357.type_key == "_exception_e18b50ad06c684":
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            local_t2p_l4371_77c1142e05_364 = _roots.bind(_Cell(value_357.value))
                                                                                                                                    else:
                                                                                                                                        raise
                                                                                                                            except BaseException as value_357:
                                                                                                                                value_356 = value_357
                                                                                                                            if not isinstance(value_356, (_Exit, _Abort)):
                                                                                                                                try:
                                                                                                                                    with _Unwinding(state, value_356):
                                                                                                                                        pass
                                                                                                                                except BaseException as value_357:
                                                                                                                                    value_356 = value_357
                                                                                                                            if value_356 is not None:
                                                                                                                                raise value_356
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_366 = local_t2p_l4369_10b889d5c3_354.get()
                                                                                                                            _stmt_stack[-1].append(value_366)
                                                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_366, True)
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_350:
                                                                                                            value_349 = value_350
                                                                                                        if not isinstance(value_349, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_349):
                                                                                                                    pass
                                                                                                            except BaseException as value_350:
                                                                                                                value_349 = value_350
                                                                                                        if value_349 is not None:
                                                                                                            raise value_349
                                                                                                    value_367 = local_t2p_l4368_ff458be6b8_347.get()
                                                                                                    _stmt_stack[-1].append(value_367)
                                                                                                    value_368 = value_367
                                                                                                return value_368
                                                                                            value_369 = _roots.keep(value_347())
                                                                                            local_t2p_l4372_9c2d854f71_369 = _roots.bind(_Cell(value_369))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_371 = local_t2p_l4362_e11180e598_319.get()
                                                                                            _stmt_stack[-1].append(value_371)
                                                                                            value_372 = _Cell(value_371)
                                                                                            _stmt_stack[-1].append(value_372)
                                                                                            value_373 = _Cell(2.0)
                                                                                            _stmt_stack[-1].append(value_373)
                                                                                            value_374 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_372, value_373)
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_375():
                                                                                                nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306, local_t2p_l4367_2e028d1c01_345
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_376 = _Cell("Object")
                                                                                                        _stmt_stack[-1].append(value_376)
                                                                                                        value_377 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_377)
                                                                                                        value_378 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_376, value_377)
                                                                                                        _stmt_stack[-1].append(value_378)
                                                                                                        value_379 = _Cell(value_378)
                                                                                                        _stmt_stack[-1].append(value_379)
                                                                                                        value_380 = _Cell("prototype")
                                                                                                        _stmt_stack[-1].append(value_380)
                                                                                                        value_381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_379, value_380)
                                                                                                        _stmt_stack[-1].append(value_381)
                                                                                                        value_382 = _Cell(value_381)
                                                                                                        _stmt_stack[-1].append(value_382)
                                                                                                        value_383 = _Cell("hasOwnProperty")
                                                                                                        _stmt_stack[-1].append(value_383)
                                                                                                        value_384 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_382, value_383)
                                                                                                        _stmt_stack[-1].append(value_384)
                                                                                                        local_t2p_l4373_d409b4a947_384 = value_384
                                                                                                        _roots.scopes[-1].append(local_t2p_l4373_d409b4a947_384)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_386 = local_t2p_l4373_d409b4a947_384
                                                                                                        value_387 = _Cell(value_386)
                                                                                                        _stmt_stack[-1].append(value_387)
                                                                                                        value_388 = "call"
                                                                                                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                                                                                                        _stmt_stack[-1].append(value_389)
                                                                                                        value_390 = _Cell(value_389)
                                                                                                        _stmt_stack[-1].append(value_390)
                                                                                                        value_391 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_387, value_390)
                                                                                                        _stmt_stack[-1].append(value_391)
                                                                                                        local_t2p_l4374_e0c9ee155b_391 = value_391
                                                                                                        _roots.scopes[-1].append(local_t2p_l4374_e0c9ee155b_391)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_393 = local_t2p_l4373_d409b4a947_384
                                                                                                        value_394 = _Cell(value_393)
                                                                                                        _stmt_stack[-1].append(value_394)
                                                                                                        value_395 = local_t2p_l4374_e0c9ee155b_391
                                                                                                        value_396 = _Cell(value_395)
                                                                                                        _stmt_stack[-1].append(value_396)
                                                                                                        value_397 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_394, value_396)
                                                                                                        _stmt_stack[-1].append(value_397)
                                                                                                        local_t2p_l4375_6f691e3b8b_397 = value_397
                                                                                                        _roots.scopes[-1].append(local_t2p_l4375_6f691e3b8b_397)
                                                                                                    value_399 = local_t2p_l4375_6f691e3b8b_397
                                                                                                    value_400 = _Cell(value_399)
                                                                                                    _stmt_stack[-1].append(value_400)
                                                                                                    value_401 = local_t2p_l4373_d409b4a947_384
                                                                                                    value_402 = _Cell(value_401)
                                                                                                    _stmt_stack[-1].append(value_402)
                                                                                                    value_403 = local_t2p_l4374_e0c9ee155b_391
                                                                                                    value_404 = _Cell(value_403)
                                                                                                    _stmt_stack[-1].append(value_404)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_405 = local_t2p_l4332_0829010def_7.get()
                                                                                                            _stmt_stack[-1].append(value_405)
                                                                                                            value_406 = _Cell(value_405)
                                                                                                            _stmt_stack[-1].append(value_406)
                                                                                                            value_407 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_406)
                                                                                                            _stmt_stack[-1].append(value_407)
                                                                                                            value_408 = _Cell(value_407)
                                                                                                            _stmt_stack[-1].append(value_408)
                                                                                                            value_409 = local_t2p_l4367_2e028d1c01_345
                                                                                                            value_410 = value_409
                                                                                                            value_411 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_410,))
                                                                                                            _stmt_stack[-1].append(value_411)
                                                                                                            value_412 = _Cell(value_411)
                                                                                                            _stmt_stack[-1].append(value_412)
                                                                                                            value_413 = _roots.keep(_Vector([value_408, value_412], 2))
                                                                                                            local_t2p_l4376_d81b473d27_413 = _roots.bind(_Cell(value_413))
                                                                                                        value_415 = _roots.keep(local_t2p_l4376_d81b473d27_413)
                                                                                                        value_416 = value_415
                                                                                                    value_417 = _Cell(value_416)
                                                                                                    _stmt_stack[-1].append(value_417)
                                                                                                    value_418 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_400, value_402, value_404, value_417)
                                                                                                    _stmt_stack[-1].append(value_418)
                                                                                                    value_419 = value_418
                                                                                                return value_419
                                                                                            value_420 = _roots.keep(value_375())
                                                                                            value_421 = _Cell(value_420)
                                                                                            _stmt_stack[-1].append(value_421)
                                                                                            value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_421)
                                                                                            value_423 = not (value_422)
                                                                                            value_424 = value_423
                                                                                            value_425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_424,))
                                                                                            _stmt_stack[-1].append(value_425)
                                                                                            value_426 = _Cell(value_425)
                                                                                            _stmt_stack[-1].append(value_426)
                                                                                            value_427 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_426)
                                                                                            if value_427:
                                                                                                def value_428():
                                                                                                    nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306, local_t2p_l4367_2e028d1c01_345
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_429 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                                                _stmt_stack[-1].append(value_429)
                                                                                                                value_430 = _Cell(value_429)
                                                                                                                _stmt_stack[-1].append(value_430)
                                                                                                                value_431 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_430)
                                                                                                                _stmt_stack[-1].append(value_431)
                                                                                                                local_t2p_l4377_dffec84233_431 = value_431
                                                                                                                _roots.scopes[-1].append(local_t2p_l4377_dffec84233_431)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_433 = local_t2p_l4377_dffec84233_431
                                                                                                                value_434 = _Cell(value_433)
                                                                                                                _stmt_stack[-1].append(value_434)
                                                                                                                value_435 = "assignProp"
                                                                                                                value_436 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_435,))
                                                                                                                _stmt_stack[-1].append(value_436)
                                                                                                                value_437 = _Cell(value_436)
                                                                                                                _stmt_stack[-1].append(value_437)
                                                                                                                value_438 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_434, value_437)
                                                                                                                _stmt_stack[-1].append(value_438)
                                                                                                                local_t2p_l4378_d68eed581e_438 = value_438
                                                                                                                _roots.scopes[-1].append(local_t2p_l4378_d68eed581e_438)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_440 = local_t2p_l4377_dffec84233_431
                                                                                                                value_441 = _Cell(value_440)
                                                                                                                _stmt_stack[-1].append(value_441)
                                                                                                                value_442 = local_t2p_l4378_d68eed581e_438
                                                                                                                value_443 = _Cell(value_442)
                                                                                                                _stmt_stack[-1].append(value_443)
                                                                                                                value_444 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_441, value_443)
                                                                                                                _stmt_stack[-1].append(value_444)
                                                                                                                local_t2p_l4379_d3a6347d35_444 = value_444
                                                                                                                _roots.scopes[-1].append(local_t2p_l4379_d3a6347d35_444)
                                                                                                            value_446 = local_t2p_l4379_d3a6347d35_444
                                                                                                            value_447 = _Cell(value_446)
                                                                                                            _stmt_stack[-1].append(value_447)
                                                                                                            value_448 = local_t2p_l4377_dffec84233_431
                                                                                                            value_449 = _Cell(value_448)
                                                                                                            _stmt_stack[-1].append(value_449)
                                                                                                            value_450 = local_t2p_l4378_d68eed581e_438
                                                                                                            value_451 = _Cell(value_450)
                                                                                                            _stmt_stack[-1].append(value_451)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_452 = local_t2p_l4332_0829010def_7.get()
                                                                                                                    _stmt_stack[-1].append(value_452)
                                                                                                                    value_453 = _Cell(value_452)
                                                                                                                    _stmt_stack[-1].append(value_453)
                                                                                                                    value_454 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_453)
                                                                                                                    _stmt_stack[-1].append(value_454)
                                                                                                                    value_455 = _Cell(value_454)
                                                                                                                    _stmt_stack[-1].append(value_455)
                                                                                                                    value_456 = local_t2p_l4367_2e028d1c01_345
                                                                                                                    value_457 = value_456
                                                                                                                    value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
                                                                                                                    _stmt_stack[-1].append(value_458)
                                                                                                                    value_459 = _Cell(value_458)
                                                                                                                    _stmt_stack[-1].append(value_459)
                                                                                                                    value_460 = _Cell("Set")
                                                                                                                    _stmt_stack[-1].append(value_460)
                                                                                                                    value_461 = _Cell(True)
                                                                                                                    _stmt_stack[-1].append(value_461)
                                                                                                                    value_462 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_460, value_461)
                                                                                                                    _stmt_stack[-1].append(value_462)
                                                                                                                    value_463 = _Cell(value_462)
                                                                                                                    _stmt_stack[-1].append(value_463)
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        try:
                                                                                                                            value_464 = _Vector([], 0)
                                                                                                                            local_t2p_l4380_748d17fabb_464 = _roots.bind(_Cell(value_464))
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        value_466 = _roots.keep(local_t2p_l4380_748d17fabb_464)
                                                                                                                        value_467 = value_466
                                                                                                                    value_468 = _Cell(value_467)
                                                                                                                    _stmt_stack[-1].append(value_468)
                                                                                                                    value_469 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_463, value_468)
                                                                                                                    _stmt_stack[-1].append(value_469)
                                                                                                                    value_470 = _Cell(value_469)
                                                                                                                    _stmt_stack[-1].append(value_470)
                                                                                                                    value_471 = _roots.keep(_Vector([value_455, value_459, value_470], 3))
                                                                                                                    local_t2p_l4381_48e05e8534_471 = _roots.bind(_Cell(value_471))
                                                                                                                value_473 = _roots.keep(local_t2p_l4381_48e05e8534_471)
                                                                                                                value_474 = value_473
                                                                                                            value_475 = _Cell(value_474)
                                                                                                            _stmt_stack[-1].append(value_475)
                                                                                                            value_476 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_447, value_449, value_451, value_475)
                                                                                                            _stmt_stack[-1].append(value_476)
                                                                                                            value_477 = value_476
                                                                                                value_428()
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_478():
                                                                                                nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306, local_t2p_l4367_2e028d1c01_345
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_479 = local_t2p_l4372_9c2d854f71_369.get()
                                                                                                        _stmt_stack[-1].append(value_479)
                                                                                                        value_480 = _Cell(value_479)
                                                                                                        _stmt_stack[-1].append(value_480)
                                                                                                        value_481 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_480)
                                                                                                        _stmt_stack[-1].append(value_481)
                                                                                                        local_t2p_l4382_33f216c8cd_481 = value_481
                                                                                                        _roots.scopes[-1].append(local_t2p_l4382_33f216c8cd_481)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_483 = local_t2p_l4382_33f216c8cd_481
                                                                                                        value_484 = _Cell(value_483)
                                                                                                        _stmt_stack[-1].append(value_484)
                                                                                                        value_485 = _Cell(0.0)
                                                                                                        _stmt_stack[-1].append(value_485)
                                                                                                        value_486 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_484, value_485)
                                                                                                        local_t2p_l4383_b7e2eeb6f2_486 = value_486
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_488 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    while True:
                                                                                                                        try:
                                                                                                                            value_490 = local_t2p_l4383_b7e2eeb6f2_486
                                                                                                                            value_491 = value_490 >= 0.0
                                                                                                                            value_492 = value_491
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        if not value_492:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_493 = local_t2p_l4382_33f216c8cd_481
                                                                                                                                    value_494 = _Cell(value_493)
                                                                                                                                    _stmt_stack[-1].append(value_494)
                                                                                                                                    value_495 = local_t2p_l4383_b7e2eeb6f2_486
                                                                                                                                    value_496 = _Cell(value_495)
                                                                                                                                    _stmt_stack[-1].append(value_496)
                                                                                                                                    value_497 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_494, value_496)
                                                                                                                                    _stmt_stack[-1].append(value_497)
                                                                                                                                    local_t2p_l4384_c9f9591cb1_497 = _roots.bind(_Cell(value_497))
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    with _roots.heap.scope_context:
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_499 = local_t2p_l4332_0829010def_7.get()
                                                                                                                                            _stmt_stack[-1].append(value_499)
                                                                                                                                            value_500 = _Cell(value_499)
                                                                                                                                            _stmt_stack[-1].append(value_500)
                                                                                                                                            value_501 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_500)
                                                                                                                                            _stmt_stack[-1].append(value_501)
                                                                                                                                            value_502 = _Cell(value_501)
                                                                                                                                            _stmt_stack[-1].append(value_502)
                                                                                                                                            value_503 = local_t2p_l4367_2e028d1c01_345
                                                                                                                                            value_504 = value_503
                                                                                                                                            value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_504,))
                                                                                                                                            _stmt_stack[-1].append(value_505)
                                                                                                                                            value_506 = _Cell(value_505)
                                                                                                                                            _stmt_stack[-1].append(value_506)
                                                                                                                                            value_507 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_502, value_506)
                                                                                                                                            _stmt_stack[-1].append(value_507)
                                                                                                                                            local_t2p_l4385_fce79bd100_507 = value_507
                                                                                                                                            _roots.scopes[-1].append(local_t2p_l4385_fce79bd100_507)
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_509 = local_t2p_l4385_fce79bd100_507
                                                                                                                                            value_510 = _Cell(value_509)
                                                                                                                                            _stmt_stack[-1].append(value_510)
                                                                                                                                            value_511 = "add"
                                                                                                                                            value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_511,))
                                                                                                                                            _stmt_stack[-1].append(value_512)
                                                                                                                                            value_513 = _Cell(value_512)
                                                                                                                                            _stmt_stack[-1].append(value_513)
                                                                                                                                            value_514 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_510, value_513)
                                                                                                                                            _stmt_stack[-1].append(value_514)
                                                                                                                                            local_t2p_l4386_42d358b2da_514 = value_514
                                                                                                                                            _roots.scopes[-1].append(local_t2p_l4386_42d358b2da_514)
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_516 = local_t2p_l4385_fce79bd100_507
                                                                                                                                            value_517 = _Cell(value_516)
                                                                                                                                            _stmt_stack[-1].append(value_517)
                                                                                                                                            value_518 = local_t2p_l4386_42d358b2da_514
                                                                                                                                            value_519 = _Cell(value_518)
                                                                                                                                            _stmt_stack[-1].append(value_519)
                                                                                                                                            value_520 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_517, value_519)
                                                                                                                                            _stmt_stack[-1].append(value_520)
                                                                                                                                            local_t2p_l4387_a1246c13e4_520 = value_520
                                                                                                                                            _roots.scopes[-1].append(local_t2p_l4387_a1246c13e4_520)
                                                                                                                                        value_522 = local_t2p_l4387_a1246c13e4_520
                                                                                                                                        value_523 = _Cell(value_522)
                                                                                                                                        _stmt_stack[-1].append(value_523)
                                                                                                                                        value_524 = local_t2p_l4385_fce79bd100_507
                                                                                                                                        value_525 = _Cell(value_524)
                                                                                                                                        _stmt_stack[-1].append(value_525)
                                                                                                                                        value_526 = local_t2p_l4386_42d358b2da_514
                                                                                                                                        value_527 = _Cell(value_526)
                                                                                                                                        _stmt_stack[-1].append(value_527)
                                                                                                                                        def value_528():
                                                                                                                                            nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306, local_t2p_l4367_2e028d1c01_345, local_t2p_l4383_b7e2eeb6f2_486
                                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                                try:
                                                                                                                                                    value_529 = local_t2p_l4384_c9f9591cb1_497.get()
                                                                                                                                                    value_530 = _Cell(value_529)
                                                                                                                                                    value_531 = _Vector([value_530], 1)
                                                                                                                                                    local_t2p_l4388_72065f51d2_531 = _roots.bind(_Cell(value_531))
                                                                                                                                                finally:
                                                                                                                                                    if _stmt_heap.tables:
                                                                                                                                                        _stmt_heap.work += 1
                                                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                            _stmt_heap.collect()
                                                                                                                                                value_533 = _roots.keep(local_t2p_l4388_72065f51d2_531)
                                                                                                                                                value_534 = value_533
                                                                                                                                            return value_534
                                                                                                                                        value_535 = _roots.keep(value_528())
                                                                                                                                        value_536 = _Cell(value_535)
                                                                                                                                        _stmt_stack[-1].append(value_536)
                                                                                                                                        value_537 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_523, value_525, value_527, value_536)
                                                                                                                                        _stmt_stack[-1].append(value_537)
                                                                                                                                        value_538 = value_537
                                                                                                                        except _Continue:
                                                                                                                            pass
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_539 = local_t2p_l4382_33f216c8cd_481
                                                                                                                                value_540 = _Cell(value_539)
                                                                                                                                _stmt_stack[-1].append(value_540)
                                                                                                                                value_541 = local_t2p_l4383_b7e2eeb6f2_486
                                                                                                                                value_542 = value_541 + 1.0
                                                                                                                                value_543 = _Cell(value_542)
                                                                                                                                _stmt_stack[-1].append(value_543)
                                                                                                                                value_544 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_540, value_543)
                                                                                                                                local_t2p_l4383_b7e2eeb6f2_486 = value_544
                                                                                                                        except _Continue:
                                                                                                                            continue
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                            except _Thrown as value_489:
                                                                                                                if value_489.type_key == "_exception_e18b50ad06c684":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l4389_9358db11ee_544 = _roots.bind(_Cell(value_489.value))
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_546 = None
                                                                                                                            try:
                                                                                                                                try:
                                                                                                                                    with _roots.heap.statement_context:
                                                                                                                                        value_548 = local_t2p_l4382_33f216c8cd_481
                                                                                                                                        value_549 = _Cell(value_548)
                                                                                                                                        _stmt_stack[-1].append(value_549)
                                                                                                                                        value_550 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_549)
                                                                                                                                except _Thrown as value_547:
                                                                                                                                    if value_547.type_key == "_exception_e18b50ad06c684":
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            local_t2p_l4390_a44832fefc_550 = _roots.bind(_Cell(value_547.value))
                                                                                                                                    else:
                                                                                                                                        raise
                                                                                                                            except BaseException as value_547:
                                                                                                                                value_546 = value_547
                                                                                                                            if not isinstance(value_546, (_Exit, _Abort)):
                                                                                                                                try:
                                                                                                                                    with _Unwinding(state, value_546):
                                                                                                                                        pass
                                                                                                                                except BaseException as value_547:
                                                                                                                                    value_546 = value_547
                                                                                                                            if value_546 is not None:
                                                                                                                                raise value_546
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_552 = local_t2p_l4389_9358db11ee_544.get()
                                                                                                                            _stmt_stack[-1].append(value_552)
                                                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_552, True)
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_489:
                                                                                                            value_488 = value_489
                                                                                                        if not isinstance(value_488, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_488):
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_553 = local_t2p_l4382_33f216c8cd_481
                                                                                                                        value_554 = _Cell(value_553)
                                                                                                                        _stmt_stack[-1].append(value_554)
                                                                                                                        value_555 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_554)
                                                                                                            except BaseException as value_489:
                                                                                                                value_488 = value_489
                                                                                                        if value_488 is not None:
                                                                                                            raise value_488
                                                                                            value_478()
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_556 = local_t2p_l4360_217da523b2_301.get()
                                                                                        _stmt_stack[-1].append(value_556)
                                                                                        value_557 = _Cell(value_556)
                                                                                        _stmt_stack[-1].append(value_557)
                                                                                        value_558 = local_t2p_l4361_0f7ae1c850_306
                                                                                        value_559 = value_558 + 1.0
                                                                                        value_560 = _Cell(value_559)
                                                                                        _stmt_stack[-1].append(value_560)
                                                                                        value_561 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_557, value_560)
                                                                                        local_t2p_l4361_0f7ae1c850_306 = value_561
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_309:
                                                                        if value_309.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l4391_4cd8ebd8c6_561 = _roots.bind(_Cell(value_309.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_563 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_565():
                                                                                                nonlocal local_t2p_l4336_ea826434d8_40, local_t2p_l4361_0f7ae1c850_306
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_566 = local_t2p_l4360_217da523b2_301.get()
                                                                                                    _stmt_stack[-1].append(value_566)
                                                                                                    value_567 = _Cell(value_566)
                                                                                                    _stmt_stack[-1].append(value_567)
                                                                                                    value_568 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_567)
                                                                                            value_565()
                                                                                        except _Thrown as value_564:
                                                                                            if value_564.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l4392_eac7993259_568 = _roots.bind(_Cell(value_564.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_564:
                                                                                        value_563 = value_564
                                                                                    if not isinstance(value_563, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_563):
                                                                                                pass
                                                                                        except BaseException as value_564:
                                                                                            value_563 = value_564
                                                                                    if value_563 is not None:
                                                                                        raise value_563
                                                                                with _roots.heap.statement_context:
                                                                                    value_570 = local_t2p_l4391_4cd8ebd8c6_561.get()
                                                                                    _stmt_stack[-1].append(value_570)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_570, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_309:
                                                                    value_308 = value_309
                                                                if not isinstance(value_308, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_308):
                                                                            with _roots.heap.statement_context:
                                                                                value_571 = local_t2p_l4360_217da523b2_301.get()
                                                                                _stmt_stack[-1].append(value_571)
                                                                                value_572 = _Cell(value_571)
                                                                                _stmt_stack[-1].append(value_572)
                                                                                value_573 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_572)
                                                                    except BaseException as value_309:
                                                                        value_308 = value_309
                                                                if value_308 is not None:
                                                                    raise value_308
                                            value_47()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_574():
                                                nonlocal local_t2p_l4336_ea826434d8_40
                                                _stmt_stack.append([])
                                                try:
                                                    value_575 = local_t2p_l4335_19ab2afd94_35.get()
                                                    _stmt_stack[-1].append(value_575)
                                                    value_576 = _Cell(value_575)
                                                    _stmt_stack[-1].append(value_576)
                                                    value_577 = local_t2p_l4336_ea826434d8_40
                                                    value_578 = value_577 + 1.0
                                                    value_579 = _Cell(value_578)
                                                    _stmt_stack[-1].append(value_579)
                                                    value_580 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_576, value_579)
                                                    local_t2p_l4336_ea826434d8_40 = value_580
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_574()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_43:
                                if value_43.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l4393_24c99acb13_580 = _roots.bind(_Cell(value_43.value))
                                        with _roots.heap.statement_context:
                                            value_582 = None
                                            try:
                                                try:
                                                    def value_584():
                                                        nonlocal local_t2p_l4336_ea826434d8_40
                                                        with _roots.heap.statement_context:
                                                            value_585 = local_t2p_l4335_19ab2afd94_35.get()
                                                            _stmt_stack[-1].append(value_585)
                                                            value_586 = _Cell(value_585)
                                                            _stmt_stack[-1].append(value_586)
                                                            value_587 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_586)
                                                    value_584()
                                                except _Thrown as value_583:
                                                    if value_583.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l4394_59d64e4a19_587 = _roots.bind(_Cell(value_583.value))
                                                    else:
                                                        raise
                                            except BaseException as value_583:
                                                value_582 = value_583
                                            if not isinstance(value_582, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_582):
                                                        pass
                                                except BaseException as value_583:
                                                    value_582 = value_583
                                            if value_582 is not None:
                                                raise value_582
                                        _stmt_stack.append([])
                                        try:
                                            value_589 = local_t2p_l4393_24c99acb13_580.get()
                                            _stmt_stack[-1].append(value_589)
                                            raise _Thrown("_exception_e18b50ad06c684", value_589, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_43:
                            value_42 = value_43
                        if not isinstance(value_42, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_42):
                                    _stmt_stack.append([])
                                    try:
                                        value_590 = local_t2p_l4335_19ab2afd94_35.get()
                                        _stmt_stack[-1].append(value_590)
                                        value_591 = _Cell(value_590)
                                        _stmt_stack[-1].append(value_591)
                                        value_592 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_591)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_43:
                                value_42 = value_43
                        if value_42 is not None:
                            raise value_42
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_593 = local_t2p_l4331_935fde7894_3.get()
                        _stmt_stack[-1].append(value_593)
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = _Cell("def")
                        _stmt_stack[-1].append(value_595)
                        value_596 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_594, value_595)
                        _stmt_stack[-1].append(value_596)
                        value_597 = _Cell(value_596)
                        _stmt_stack[-1].append(value_597)
                        value_598 = _Cell("unionFallback")
                        _stmt_stack[-1].append(value_598)
                        value_599 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_597, value_598)
                        _stmt_stack[-1].append(value_599)
                        value_600 = _Cell(value_599)
                        _stmt_stack[-1].append(value_600)
                        value_601 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_600)
                        value_602 = not (value_601)
                        value_603 = value_602
                        value_604 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_603,))
                        _stmt_stack[-1].append(value_604)
                        local_t2p_l4395_dfd8ef36df_604 = value_604
                        _roots.scopes[-1].append(local_t2p_l4395_dfd8ef36df_604)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_606 = local_t2p_l4395_dfd8ef36df_604
                    value_607 = _Cell(value_606)
                    _stmt_stack[-1].append(value_607)
                    value_608 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_607)
                    if value_608:
                        value_610 = local_t2p_l4333_0d107f8b4b_11.get()
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell(value_610)
                        _stmt_stack[-1].append(value_611)
                        value_612 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_611)
                        _stmt_stack[-1].append(value_612)
                        value_613 = _Cell(value_612)
                        _stmt_stack[-1].append(value_613)
                        value_614 = 1.0
                        value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_614,))
                        _stmt_stack[-1].append(value_615)
                        value_616 = _Cell(value_615)
                        _stmt_stack[-1].append(value_616)
                        value_617 = _Cell("Gt")
                        _stmt_stack[-1].append(value_617)
                        value_618 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_613, value_616, value_617)
                        value_619 = value_618
                        value_620 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_619,))
                        _stmt_stack[-1].append(value_620)
                        value_609 = value_620
                    else:
                        value_621 = local_t2p_l4395_dfd8ef36df_604
                        value_609 = value_621
                    value_622 = _roots.keep(value_609)
                value_623 = _Cell(value_622)
                _stmt_stack[-1].append(value_623)
                value_624 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_623)
                if value_624:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_625 = local_t2p_l4332_0829010def_7.get()
                                _stmt_stack[-1].append(value_625)
                                value_626 = _Cell(value_625)
                                _stmt_stack[-1].append(value_626)
                                value_627 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_626)
                                _stmt_stack[-1].append(value_627)
                                value_628 = _Cell(value_627)
                                _stmt_stack[-1].append(value_628)
                                value_629 = local_t2p_l4331_935fde7894_3.get()
                                _stmt_stack[-1].append(value_629)
                                value_630 = _Cell(value_629)
                                _stmt_stack[-1].append(value_630)
                                value_631 = _Cell("def")
                                _stmt_stack[-1].append(value_631)
                                value_632 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_630, value_631)
                                _stmt_stack[-1].append(value_632)
                                value_633 = _Cell(value_632)
                                _stmt_stack[-1].append(value_633)
                                value_634 = _Cell("discriminator")
                                _stmt_stack[-1].append(value_634)
                                value_635 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_633, value_634)
                                _stmt_stack[-1].append(value_635)
                                value_636 = _Cell(value_635)
                                _stmt_stack[-1].append(value_636)
                                value_637 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_628, value_636)
                                _stmt_stack[-1].append(value_637)
                                local_t2p_l4396_912d7539aa_637 = value_637
                                _roots.scopes[-1].append(local_t2p_l4396_912d7539aa_637)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_639 = local_t2p_l4396_912d7539aa_637
                            value_640 = value_639.tag
                            value_641 = value_640 == 0
                            value_642 = value_641
                            if not value_641:
                                value_643 = local_t2p_l4396_912d7539aa_637
                                value_644 = value_643.tag
                                value_645 = value_644 == 1
                                value_642 = value_645
                            if value_642:
                                value_647 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_647)
                                value_646 = value_647
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_648 = local_t2p_l4396_912d7539aa_637
                                        local_t2p_l4397_fa1a301610_648 = value_648
                                        _roots.scopes[-1].append(local_t2p_l4397_fa1a301610_648)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_650 = local_t2p_l4397_fa1a301610_648
                                        value_651 = _Cell(value_650)
                                        _stmt_stack[-1].append(value_651)
                                        value_652 = "delete"
                                        value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_652,))
                                        _stmt_stack[-1].append(value_653)
                                        value_654 = _Cell(value_653)
                                        _stmt_stack[-1].append(value_654)
                                        value_655 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_651, value_654)
                                        _stmt_stack[-1].append(value_655)
                                        local_t2p_l4398_d58d484934_655 = value_655
                                        _roots.scopes[-1].append(local_t2p_l4398_d58d484934_655)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_657 = local_t2p_l4397_fa1a301610_648
                                        value_658 = _Cell(value_657)
                                        _stmt_stack[-1].append(value_658)
                                        value_659 = local_t2p_l4398_d58d484934_655
                                        value_660 = _Cell(value_659)
                                        _stmt_stack[-1].append(value_660)
                                        value_661 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_658, value_660)
                                        _stmt_stack[-1].append(value_661)
                                        local_t2p_l4399_5040843cd2_661 = value_661
                                        _roots.scopes[-1].append(local_t2p_l4399_5040843cd2_661)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_663 = local_t2p_l4399_5040843cd2_661
                                    value_664 = _Cell(value_663)
                                    _stmt_stack[-1].append(value_664)
                                    value_665 = local_t2p_l4397_fa1a301610_648
                                    value_666 = _Cell(value_665)
                                    _stmt_stack[-1].append(value_666)
                                    value_667 = local_t2p_l4398_d58d484934_655
                                    value_668 = _Cell(value_667)
                                    _stmt_stack[-1].append(value_668)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_669 = _Cell("undefined")
                                            _stmt_stack[-1].append(value_669)
                                            value_670 = _Cell(True)
                                            _stmt_stack[-1].append(value_670)
                                            value_671 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_669, value_670)
                                            _stmt_stack[-1].append(value_671)
                                            value_672 = _Cell(value_671)
                                            _stmt_stack[-1].append(value_672)
                                            value_673 = _roots.keep(_Vector([value_672], 1))
                                            local_t2p_l4400_f45c5dbc9a_673 = _roots.bind(_Cell(value_673))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_675 = _roots.keep(local_t2p_l4400_f45c5dbc9a_673)
                                        value_676 = value_675
                                    value_677 = _Cell(value_676)
                                    _stmt_stack[-1].append(value_677)
                                    value_678 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_664, value_666, value_668, value_677)
                                    _stmt_stack[-1].append(value_678)
                                    value_679 = value_678
                                value_646 = value_679
                            value_680 = _roots.keep(value_646)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_681 = local_t2p_l4332_0829010def_7.get()
                _stmt_stack[-1].append(value_681)
                value_682 = _Cell(value_681)
                _stmt_stack[-1].append(value_682)
                value_683 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_682)
                _stmt_stack[-1].append(value_683)
                raise _Return(value_683)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_684 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_684)
                raise _Return(value_684)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4a411b23a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4a411b23a9(state, local_t2p_l5014_604d5779ed_0, local_t2p_l5015_6a75d70318_1, local_t2p_l5016_3a297eb75b_2, local_t2p_l5017_923756c6e0_3, local_t2p_l5018_1419546973_4, local_t2p_l5019_387df45591_5, local_t2p_l5020_62e908d2eb_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4a411b23a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a411b23a9, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a411b23a9:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4a411b23a9 = True
    with state._heap.frame(state, (local_t2p_l5014_604d5779ed_0, local_t2p_l5015_6a75d70318_1, local_t2p_l5016_3a297eb75b_2, local_t2p_l5017_923756c6e0_3, local_t2p_l5018_1419546973_4, local_t2p_l5019_387df45591_5, local_t2p_l5020_62e908d2eb_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5020_62e908d2eb_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("issues")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("length")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l5014_604d5779ed_0.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell("issues")
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l5021_f36dc9c2ca_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l5021_f36dc9c2ca_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l5021_f36dc9c2ca_20
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = "push"
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l5022_4a32c243d8_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l5022_4a32c243d8_27)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l5021_f36dc9c2ca_20
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l5022_4a32c243d8_27
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l5023_e2c822e797_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l5023_e2c822e797_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = local_t2p_l5023_e2c822e797_33
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l5021_f36dc9c2ca_20
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l5022_4a32c243d8_27
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = _Vector([], 0)
                                    local_t2p_l5024_fb067e6d2a_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = _roots.keep(local_t2p_l5024_fb067e6d2a_41)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_45 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            local_t2p_l5025_e4bd63a22f_47 = value_47
                                            _roots.scopes[-1].append(local_t2p_l5025_e4bd63a22f_47)
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l5025_e4bd63a22f_47
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = "prefixIssues"
                                            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _Cell(value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                                            _stmt_stack[-1].append(value_54)
                                            local_t2p_l5026_a2290afc54_54 = value_54
                                            _roots.scopes[-1].append(local_t2p_l5026_a2290afc54_54)
                                        with _roots.heap.statement_context:
                                            value_56 = local_t2p_l5025_e4bd63a22f_47
                                            value_57 = _Cell(value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = local_t2p_l5026_a2290afc54_54
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                                            _stmt_stack[-1].append(value_60)
                                            local_t2p_l5027_6525e61d02_60 = value_60
                                            _roots.scopes[-1].append(local_t2p_l5027_6525e61d02_60)
                                        value_62 = local_t2p_l5027_6525e61d02_60
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = local_t2p_l5025_e4bd63a22f_47
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l5026_a2290afc54_54
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        def value_68():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_69 = local_t2p_l5015_6a75d70318_1.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _Cell(value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = local_t2p_l5020_62e908d2eb_6.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = _Cell(value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _roots.keep(_Vector([value_70, value_75], 2))
                                                    local_t2p_l5028_5d81010ed6_76 = _roots.bind(_Cell(value_76))
                                                value_78 = _roots.keep(local_t2p_l5028_5d81010ed6_76)
                                                value_79 = value_78
                                            return value_79
                                        value_80 = _roots.keep(value_68())
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = value_82
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_44, value_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = _roots.keep(local_t2p_l5024_fb067e6d2a_41)
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l5014_604d5779ed_0.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("value")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l5029_949841633e_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l5029_949841633e_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l5016_3a297eb75b_2.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l5030_5ecd157035_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l5030_5ecd157035_98)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_100 = local_t2p_l5020_62e908d2eb_6.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("value")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l5031_3c8d650d3a_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l5031_3c8d650d3a_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l5029_949841633e_94
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l5030_5ecd157035_98
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l5031_3c8d650d3a_103
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = local_t2p_l5031_3c8d650d3a_103
                        value_114 = value_113
                    value_115 = _roots.keep(value_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1909669df2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1909669df2(state, local_t2p_l5473_b75e24297f_0, local_t2p_l5474_94ed169056_1, local_t2p_l5475_5d0c28dc23_2, local_t2p_l5476_3e8eca2f1f_3, local_t2p_l5477_846a28ad1d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1909669df2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1909669df2, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1909669df2:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1909669df2 = True
    with state._heap.frame(state, (local_t2p_l5473_b75e24297f_0, local_t2p_l5474_94ed169056_1, local_t2p_l5475_5d0c28dc23_2, local_t2p_l5476_3e8eca2f1f_3, local_t2p_l5477_846a28ad1d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5473_b75e24297f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5477_846a28ad1d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5474_94ed169056_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5475_5d0c28dc23_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5477_846a28ad1d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_c3eb8dc365(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970(state, local_t2p_l5515_9678df56b5_0, local_t2p_l5516_82633fc9a6_1, local_t2p_l5517_c6cf9cb26e_2, local_t2p_l5518_bbbe6beeca_3, local_t2p_l5519_c0283bac57_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970, unit_15117e683c2d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0471cd0970 = True
    with state._heap.frame(state, (local_t2p_l5515_9678df56b5_0, local_t2p_l5516_82633fc9a6_1, local_t2p_l5517_c6cf9cb26e_2, local_t2p_l5518_bbbe6beeca_3, local_t2p_l5519_c0283bac57_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5515_9678df56b5_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5519_c0283bac57_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5516_82633fc9a6_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5517_c6cf9cb26e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_e6840c0739(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_09c3ca0b89 = False
def fn____npm_cache_packages_e149b34141797f1bdf_09c3ca0b89(state, local_t2p_l5621_b8e019cf84_0, local_t2p_l5622_6bf3148915_1, local_t2p_l5623_1f38ab660c_2, local_t2p_l5624_7a0aeb9178_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_09c3ca0b89"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_09c3ca0b89, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_09c3ca0b89:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_09c3ca0b89 = True
    with state._heap.frame(state, (local_t2p_l5621_b8e019cf84_0, local_t2p_l5622_6bf3148915_1, local_t2p_l5623_1f38ab660c_2, local_t2p_l5624_7a0aeb9178_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5624_7a0aeb9178_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5621_b8e019cf84_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5622_6bf3148915_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5624_7a0aeb9178_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_1bcae9abca(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a = False
def fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a(state, local_t2p_l5663_7f71aa1748_0, local_t2p_l5664_2cfa0b4e25_1, local_t2p_l5665_e62cb91f52_2, local_t2p_l5666_cb42dfcded_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d70dbeb65a = True
    with state._heap.frame(state, (local_t2p_l5663_7f71aa1748_0, local_t2p_l5664_2cfa0b4e25_1, local_t2p_l5665_e62cb91f52_2, local_t2p_l5666_cb42dfcded_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5666_cb42dfcded_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5663_7f71aa1748_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5664_2cfa0b4e25_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5666_cb42dfcded_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_46474f389d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd(state, local_t2p_l5757_283305575d_0, local_t2p_l5758_85d6f60ce0_1, local_t2p_l5759_c58c56e003_2, local_t2p_l5760_d12f671403_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd = True
    with state._heap.frame(state, (local_t2p_l5757_283305575d_0, local_t2p_l5758_85d6f60ce0_1, local_t2p_l5759_c58c56e003_2, local_t2p_l5760_d12f671403_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5760_d12f671403_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5757_283305575d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5758_85d6f60ce0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5760_d12f671403_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_70bf434d3e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7aeb7cb5c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7aeb7cb5c3(state, local_t2p_l5988_da93ab3b43_0, local_t2p_l5989_9b14e0ae60_1, local_t2p_l5990_6864455e70_2, local_t2p_l5991_ba1745a247_3, local_t2p_l5992_682d954376_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7aeb7cb5c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7aeb7cb5c3, unit_27fa1200fdb8, unit_31bab27ef392, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5bb352bec5, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7aeb7cb5c3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7aeb7cb5c3 = True
    with state._heap.frame(state, (local_t2p_l5988_da93ab3b43_0, local_t2p_l5989_9b14e0ae60_1, local_t2p_l5990_6864455e70_2, local_t2p_l5991_ba1745a247_3, local_t2p_l5992_682d954376_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l5993_170a2c99cc_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l5993_170a2c99cc_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l5993_170a2c99cc_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l5994_4779b21388_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l5994_4779b21388_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5993_170a2c99cc_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l5994_4779b21388_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5995_0b4805409e_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5995_0b4805409e_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l5995_0b4805409e_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l5993_170a2c99cc_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l5994_4779b21388_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l5991_ba1745a247_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l5992_682d954376_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l5996_f062c9b08c_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l5996_f062c9b08c_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_42)
                        _stmt_stack[-1].append(value_43)
                        local_t2p_l5997_1a80ab9b49_43 = value_43
                        _roots.scopes[-1].append(local_t2p_l5997_1a80ab9b49_43)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_45 = local_t2p_l5997_1a80ab9b49_43
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = "defineLazyInternal"
                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_46, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l5998_2e41904fb1_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l5998_2e41904fb1_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l5997_1a80ab9b49_43
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l5998_2e41904fb1_50
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_53, value_55)
                        _stmt_stack[-1].append(value_56)
                        local_t2p_l5999_c18e8be443_56 = value_56
                        _roots.scopes[-1].append(local_t2p_l5999_c18e8be443_56)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = local_t2p_l5999_c18e8be443_56
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = local_t2p_l5997_1a80ab9b49_43
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l5998_2e41904fb1_50
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l5991_ba1745a247_3.get()
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = "optin"
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell("")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(1.0)
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell("(zod) => zod.def.innerType._zod.optin === \"defaulted\" ? \"defaulted\" : \"optional\"")
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(False)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _Cell(True)
                            _stmt_stack[-1].append(value_73)
                            def value_74():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_74()
                                return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1), (state, ))
                            value_75 = _roots.keep(value_74())
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_69, value_70, value_71, value_72, value_73, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _roots.keep(_Vector([value_65, value_68, value_78], 3))
                            local_t2p_l6000_387b0aad9f_79 = _roots.bind(_Cell(value_79))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_81 = _roots.keep(local_t2p_l6000_387b0aad9f_79)
                        value_82 = value_81
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_59, value_61, value_63, value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = value_84
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_86 = local_t2p_l5991_ba1745a247_3.get()
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("_zod")
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l6001_2b2b2005b1_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l6001_2b2b2005b1_89)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = "optout"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                        local_t2p_l6002_05903301f3_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l6002_05903301f3_92)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_94 = "optional"
                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                            local_t2p_l6003_af1e89a6e5_95 = value_95
                            _roots.scopes[-1].append(local_t2p_l6003_af1e89a6e5_95)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l6001_2b2b2005b1_89
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l6002_05903301f3_92
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l6003_af1e89a6e5_95
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(True)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_98, value_100, value_102, value_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_105 = local_t2p_l6003_af1e89a6e5_95
                        value_106 = value_105
                    value_107 = _roots.keep(value_106)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_108 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_109)
                        _stmt_stack[-1].append(value_110)
                        local_t2p_l6004_b6e5ba4ec0_110 = value_110
                        _roots.scopes[-1].append(local_t2p_l6004_b6e5ba4ec0_110)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l6004_b6e5ba4ec0_110
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = "defineLazyInternal"
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_113, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l6005_6e8985bb74_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l6005_6e8985bb74_117)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l6004_b6e5ba4ec0_110
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l6005_6e8985bb74_117
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_120, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l6006_895f9a9fa4_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l6006_895f9a9fa4_123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_125 = local_t2p_l6006_895f9a9fa4_123
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    value_127 = local_t2p_l6004_b6e5ba4ec0_110
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = local_t2p_l6005_6e8985bb74_117
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_131 = local_t2p_l5991_ba1745a247_3.get()
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = "values"
                            value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_133,))
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell("")
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(1.0)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell("(zod) => {\n        const values = zod.def.innerType._zod.values;\n        return values ? new Set([...values, undefined]) : undefined;\n    }")
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(False)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(True)
                            _stmt_stack[-1].append(value_140)
                            def value_141():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ad74878543(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_141()
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ad74878543, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ad74878543), (state, ))
                            value_142 = _roots.keep(value_141())
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_136, value_137, value_138, value_139, value_140, value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _roots.keep(_Vector([value_132, value_135, value_145], 3))
                            local_t2p_l6007_a80bbbd98f_146 = _roots.bind(_Cell(value_146))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_148 = _roots.keep(local_t2p_l6007_a80bbbd98f_146)
                        value_149 = value_148
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_126, value_128, value_130, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = value_151
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_153 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_153)
                        value_154 = _Cell(value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_154)
                        _stmt_stack[-1].append(value_155)
                        local_t2p_l6008_2d3cdf84aa_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l6008_2d3cdf84aa_155)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_157 = local_t2p_l6008_2d3cdf84aa_155
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = "defineLazyInternal"
                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                        _stmt_stack[-1].append(value_162)
                        local_t2p_l6009_91e220ed4b_162 = value_162
                        _roots.scopes[-1].append(local_t2p_l6009_91e220ed4b_162)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_164 = local_t2p_l6008_2d3cdf84aa_155
                        value_165 = _Cell(value_164)
                        _stmt_stack[-1].append(value_165)
                        value_166 = local_t2p_l6009_91e220ed4b_162
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                        _stmt_stack[-1].append(value_168)
                        local_t2p_l6010_f7ad24fd0c_168 = value_168
                        _roots.scopes[-1].append(local_t2p_l6010_f7ad24fd0c_168)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_170 = local_t2p_l6010_f7ad24fd0c_168
                    value_171 = _Cell(value_170)
                    _stmt_stack[-1].append(value_171)
                    value_172 = local_t2p_l6008_2d3cdf84aa_155
                    value_173 = _Cell(value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = local_t2p_l6009_91e220ed4b_162
                    value_175 = _Cell(value_174)
                    _stmt_stack[-1].append(value_175)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_176 = local_t2p_l5991_ba1745a247_3.get()
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = "pattern"
                            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = _Cell("")
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(1.0)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell("(zod) => {\n        const pattern = zod.def.innerType._zod.pattern;\n        return pattern ? new RegExp(`^(${util.cleanRegex(pattern.source)})?$`) : undefined;\n    }")
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(False)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(True)
                            _stmt_stack[-1].append(value_185)
                            def value_186():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_73361fa3b3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_186()
                                return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_73361fa3b3, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_73361fa3b3), (state, ))
                            value_187 = _roots.keep(value_186())
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_181, value_182, value_183, value_184, value_185, value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = _roots.keep(_Vector([value_177, value_180, value_190], 3))
                            local_t2p_l6011_69649efa08_191 = _roots.bind(_Cell(value_191))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_193 = _roots.keep(local_t2p_l6011_69649efa08_191)
                        value_194 = value_193
                    value_195 = _Cell(value_194)
                    _stmt_stack[-1].append(value_195)
                    value_196 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_195)
                    _stmt_stack[-1].append(value_196)
                    value_197 = value_196
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_198 = local_t2p_l5991_ba1745a247_3.get()
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell("_zod")
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_199, value_200)
                        _stmt_stack[-1].append(value_201)
                        local_t2p_l6012_fef4d60d7a_201 = value_201
                        _roots.scopes[-1].append(local_t2p_l6012_fef4d60d7a_201)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_203 = "parse"
                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                        local_t2p_l6013_1305f189bb_204 = value_204
                        _roots.scopes[-1].append(local_t2p_l6013_1305f189bb_204)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_206 = _Cell("")
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(2.0)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell("(payload, ctx) => {\n        if (payload.value === undefined) {\n            // Only the top rung substitutes a value for absence; everything else leaves it intact, which is what .optional() means.\n            if (def.innerType._zod.optin !== \"defaulted\")\n                return payload;\n            // Its own payload, for the same reason $ZodCatch gets one: a pipe forwards an unrecognized key through the caller's issues array, and this must not read that as the substituting schema failing and drop it.\n            const result = def.innerType._zod.run({ value: payload.value, issues: [] }, ctx);\n            if (result instanceof Promise)\n                return result.then((result) => handleOptionalResult(payload, result));\n            return handleOptionalResult(payload, result);\n        }\n        return def.innerType._zod.run(payload, ctx);\n    }")
                            _stmt_stack[-1].append(value_208)
                            value_209 = _Cell(False)
                            _stmt_stack[-1].append(value_209)
                            value_210 = _Cell(True)
                            _stmt_stack[-1].append(value_210)
                            value_211 = local_t2p_l5992_682d954376_4.get()
                            _stmt_stack[-1].append(value_211)
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            def value_213(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e1a97b638e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_214 = capture0.get()
                                    value_215 = _storage._copy_e18b50ad06c684(value_214, True)
                                    value_216 = _Cell(value_215)
                                    return value_213(value_216)
                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e1a97b638e, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e1a97b638e), (state, capture0,))
                            value_217 = _roots.keep(value_213(value_212))
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_206, value_207, value_208, value_209, value_210, value_218)
                            _stmt_stack[-1].append(value_219)
                            local_t2p_l6014_4f5f0eb867_219 = value_219
                            _roots.scopes[-1].append(local_t2p_l6014_4f5f0eb867_219)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_221 = local_t2p_l6012_fef4d60d7a_201
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = local_t2p_l6013_1305f189bb_204
                            value_224 = _Cell(value_223)
                            _stmt_stack[-1].append(value_224)
                            value_225 = local_t2p_l6014_4f5f0eb867_219
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(True)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_222, value_224, value_226, value_227)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_229 = local_t2p_l6014_4f5f0eb867_219
                        value_230 = value_229
                    value_231 = _roots.keep(value_230)
            except (_Return, _Thrown) as _stmt_error:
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
                value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_232)
                return value_232
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f4b5a572 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b1f4b5a572(state, local_t2p_l6031_f937c749e4_0, local_t2p_l6032_392143a743_1, local_t2p_l6033_d3d4feccfe_2, local_t2p_l6034_8a60659975_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1f4b5a572"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f4b5a572, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f4b5a572:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b1f4b5a572 = True
    with state._heap.frame(state, (local_t2p_l6031_f937c749e4_0, local_t2p_l6032_392143a743_1, local_t2p_l6033_d3d4feccfe_2, local_t2p_l6034_8a60659975_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6034_8a60659975_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6031_f937c749e4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6032_392143a743_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6034_8a60659975_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_8a86284d83(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_645a649f30 = False
def fn____npm_cache_packages_e149b34141797f1bdf_645a649f30(state, local_t2p_l6114_f6578546c7_0, local_t2p_l6115_b2ed1e25db_1, local_t2p_l6116_9c3b128a1d_2, local_t2p_l6117_4856d3e03c_3, local_t2p_l6118_f482bee9db_4, local_t2p_l6119_742f8aec5d_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_645a649f30"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_645a649f30, unit_232313f05355, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_645a649f30:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_645a649f30 = True
    with state._heap.frame(state, (local_t2p_l6114_f6578546c7_0, local_t2p_l6115_b2ed1e25db_1, local_t2p_l6116_9c3b128a1d_2, local_t2p_l6117_4856d3e03c_3, local_t2p_l6118_f482bee9db_4, local_t2p_l6119_742f8aec5d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l6118_f482bee9db_4.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("value")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    try:
                        value_19 = local_t2p_l6118_f482bee9db_4.get()
                        _roots.operands[0].append(value_19)
                        return value_19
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
                        value_20 = local_t2p_l6114_f6578546c7_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("innerType")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("_zod")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l6120_ed00767ef4_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l6120_ed00767ef4_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l6120_ed00767ef4_26
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = "run"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l6121_7bb6c8a350_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l6121_7bb6c8a350_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_35 = local_t2p_l6120_ed00767ef4_26
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l6121_7bb6c8a350_33
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l6122_da49bb85ec_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l6122_da49bb85ec_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_41 = local_t2p_l6122_da49bb85ec_39
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = local_t2p_l6120_ed00767ef4_26
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = local_t2p_l6121_7bb6c8a350_33
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    with _roots.heap.scope_context:
                        try:
                            value_47 = local_t2p_l6118_f482bee9db_4.get()
                            value_48 = _Cell(value_47)
                            value_49 = local_t2p_l6119_742f8aec5d_5.get()
                            value_50 = _Cell(value_49)
                            value_51 = _Vector([value_48, value_50], 2)
                            local_t2p_l6123_fa7f801491_51 = _roots.bind(_Cell(value_51))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_53 = _roots.keep(local_t2p_l6123_fa7f801491_51)
                        value_54 = value_53
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = value_56
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e5ed8e51 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f9e5ed8e51(state, local_t2p_l6184_51e5d57680_0, local_t2p_l6185_430745ea10_1, local_t2p_l6186_35fd7a17ea_2, local_t2p_l6187_14be9e56e7_3, local_t2p_l6188_1a15824d17_4, local_t2p_l6189_eaa13f655f_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f9e5ed8e51"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e5ed8e51, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5bb352bec5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e5ed8e51:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f9e5ed8e51 = True
    with state._heap.frame(state, (local_t2p_l6184_51e5d57680_0, local_t2p_l6185_430745ea10_1, local_t2p_l6186_35fd7a17ea_2, local_t2p_l6187_14be9e56e7_3, local_t2p_l6188_1a15824d17_4, local_t2p_l6189_eaa13f655f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("result")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l6190_675f53c946_9 = value_9
                _roots.scopes[-1].append(local_t2p_l6190_675f53c946_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l6189_eaa13f655f_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("direction")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = "backward"
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_15, value_18)
                value_20 = value_19
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_22)
                if value_23:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l6184_51e5d57680_0.get()
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell("innerType")
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("_zod")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l6191_89dbb684fc_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l6191_89dbb684fc_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l6191_89dbb684fc_30
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = "run"
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l6192_b66ef28345_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l6192_b66ef28345_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l6191_89dbb684fc_30
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l6192_b66ef28345_37
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l6193_5989a5b625_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l6193_5989a5b625_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = local_t2p_l6193_5989a5b625_43
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l6191_89dbb684fc_30
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l6192_b66ef28345_37
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            with _roots.heap.scope_context:
                                try:
                                    value_51 = local_t2p_l6188_1a15824d17_4.get()
                                    value_52 = _Cell(value_51)
                                    value_53 = local_t2p_l6189_eaa13f655f_5.get()
                                    value_54 = _Cell(value_53)
                                    value_55 = _Vector([value_52, value_54], 2)
                                    local_t2p_l6194_e4ec62d29b_55 = _roots.bind(_Cell(value_55))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_57 = _roots.keep(local_t2p_l6194_e4ec62d29b_55)
                                value_58 = value_57
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = value_60
                        _roots.operands[0].append(value_61)
                        return value_61
                    except (_Return, _Thrown) as _stmt_error:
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
                value_62 = local_t2p_l6188_1a15824d17_4.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("value")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("undefined")
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(True)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_66, value_70)
                value_72 = value_71
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_76 = local_t2p_l6188_1a15824d17_4.get()
                                local_t2p_l6195_6790356366_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l6195_6790356366_76)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_78 = "value"
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                local_t2p_l6196_0681273044_79 = value_79
                                _roots.scopes[-1].append(local_t2p_l6196_0681273044_79)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l6184_51e5d57680_0.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("defaultValue")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_82, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    local_t2p_l6197_c1412a0da9_84 = value_84
                                    _roots.scopes[-1].append(local_t2p_l6197_c1412a0da9_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_86 = local_t2p_l6195_6790356366_76
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l6196_0681273044_79
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l6197_c1412a0da9_84
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell(True)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_87, value_89, value_91, value_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = local_t2p_l6197_c1412a0da9_84
                                value_95 = value_94
                            value_96 = _roots.keep(value_95)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_97 = local_t2p_l6188_1a15824d17_4.get()
                        _roots.operands[0].append(value_97)
                        return value_97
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
                value_98 = local_t2p_l6190_675f53c946_9
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_100 = local_t2p_l6184_51e5d57680_0.get()
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("innerType")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell("_zod")
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l6198_17311edfc3_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l6198_17311edfc3_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l6198_17311edfc3_106
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = "run"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_109, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l6199_e23fdbe53c_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l6199_e23fdbe53c_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l6198_17311edfc3_106
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l6199_e23fdbe53c_113
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_116, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l6200_3728d71615_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l6200_3728d71615_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = local_t2p_l6200_3728d71615_119
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l6198_17311edfc3_106
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = local_t2p_l6199_e23fdbe53c_113
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    with _roots.heap.scope_context:
                        try:
                            value_127 = local_t2p_l6188_1a15824d17_4.get()
                            value_128 = _Cell(value_127)
                            value_129 = local_t2p_l6189_eaa13f655f_5.get()
                            value_130 = _Cell(value_129)
                            value_131 = _Vector([value_128, value_130], 2)
                            local_t2p_l6201_9e9ad5638a_131 = _roots.bind(_Cell(value_131))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_133 = _roots.keep(local_t2p_l6201_9e9ad5638a_131)
                        value_134 = value_133
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_122, value_124, value_126, value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = value_136
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = local_t2p_l6190_675f53c946_9
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("Promise")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(True)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_144, value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_143, value_147)
                value_149 = value_148
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_151)
                if value_152:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_153 = local_t2p_l6190_675f53c946_9
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_154)
                                _stmt_stack[-1].append(value_155)
                                local_t2p_l6202_37afa10676_155 = value_155
                                _roots.scopes[-1].append(local_t2p_l6202_37afa10676_155)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_157 = local_t2p_l6202_37afa10676_155
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = "then"
                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                                _stmt_stack[-1].append(value_162)
                                local_t2p_l6203_413ec9eed4_162 = value_162
                                _roots.scopes[-1].append(local_t2p_l6203_413ec9eed4_162)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_164 = local_t2p_l6202_37afa10676_155
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = local_t2p_l6203_413ec9eed4_162
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                                _stmt_stack[-1].append(value_168)
                                local_t2p_l6204_98ec5b9c5f_168 = value_168
                                _roots.scopes[-1].append(local_t2p_l6204_98ec5b9c5f_168)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_170 = local_t2p_l6204_98ec5b9c5f_168
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = local_t2p_l6202_37afa10676_155
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = local_t2p_l6203_413ec9eed4_162
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_176 = _Cell("")
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_177)
                                    value_178 = _Cell("(result) => handleDefaultResult(result, def)")
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = _Cell(False)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(True)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = local_t2p_l6184_51e5d57680_0.get()
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = _Cell(value_181)
                                    _stmt_stack[-1].append(value_182)
                                    def value_183(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_c71155e900(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_184 = capture0.get()
                                            value_185 = _storage._copy_e18b50ad06c684(value_184, True)
                                            value_186 = _Cell(value_185)
                                            return value_183(value_186)
                                        return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_c71155e900, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_c71155e900), (state, capture0,))
                                    value_187 = _roots.keep(value_183(value_182))
                                    value_188 = _Cell(value_187)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_176, value_177, value_178, value_179, value_180, value_188)
                                    _stmt_stack[-1].append(value_189)
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = _roots.keep(_Vector([value_190], 1))
                                    local_t2p_l6205_7804cefe6d_191 = _roots.bind(_Cell(value_191))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_193 = _roots.keep(local_t2p_l6205_7804cefe6d_191)
                                value_194 = value_193
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = value_196
                        _roots.operands[0].append(value_197)
                        return value_197
                    except (_Return, _Thrown) as _stmt_error:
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
                value_198 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:88001")
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell("handleDefaultResult")
                _stmt_stack[-1].append(value_199)
                value_200 = _Cell(2.0)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell("function handleDefaultResult(payload, def) {\n    if (payload.value === undefined) {\n        payload.value = def.defaultValue;\n    }\n    return payload;\n}")
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(True)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(True)
                _stmt_stack[-1].append(value_203)
                def value_204():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_39251b8eba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_204()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_39251b8eba, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_39251b8eba), (state, ))
                value_205 = _roots.keep(value_204())
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_198, value_199, value_200, value_201, value_202, value_203, value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_211 = local_t2p_l6190_675f53c946_9
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = local_t2p_l6184_51e5d57680_0.get()
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = _roots.keep(_Vector([value_214, value_216], 2))
                        local_t2p_l6206_81fd9314b8_217 = _roots.bind(_Cell(value_217))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_219 = _roots.keep(local_t2p_l6206_81fd9314b8_217)
                    value_220 = value_219
                value_221 = _Cell(value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell("handleDefaultResult")
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(True)
                _stmt_stack[-1].append(value_223)
                value_224 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_208, value_210, value_221, value_222, value_223)
                _stmt_stack[-1].append(value_224)
                _roots.operands[0].append(value_224)
                return value_224
            except (_Return, _Thrown) as _stmt_error:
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
                value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_225)
                return value_225
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d = False
def fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d(state, local_t2p_l6307_c0bfb22280_0, local_t2p_l6308_c86a77679f_1, local_t2p_l6309_01415672e3_2, local_t2p_l6310_21487db765_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8fd5d5ee1d = True
    with state._heap.frame(state, (local_t2p_l6307_c0bfb22280_0, local_t2p_l6308_c86a77679f_1, local_t2p_l6309_01415672e3_2, local_t2p_l6310_21487db765_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6310_21487db765_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6307_c0bfb22280_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6308_c86a77679f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6310_21487db765_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_a022fdcc60(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29c44fcb = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c29c44fcb(state, local_t2p_l6505_60d6a56442_0, local_t2p_l6506_c2756ad14e_1, local_t2p_l6507_9b8ef28dda_2, local_t2p_l6508_4bc0603350_3, local_t2p_l6509_644764e5f6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c29c44fcb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29c44fcb, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29c44fcb:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29c44fcb = True
    with state._heap.frame(state, (local_t2p_l6505_60d6a56442_0, local_t2p_l6506_c2756ad14e_1, local_t2p_l6507_9b8ef28dda_2, local_t2p_l6508_4bc0603350_3, local_t2p_l6509_644764e5f6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6505_60d6a56442_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6509_644764e5f6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6506_c2756ad14e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6507_9b8ef28dda_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6509_644764e5f6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l6509_644764e5f6_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_e92d31153d(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_53fe3fa056 = False
def fn____npm_cache_packages_e149b34141797f1bdf_53fe3fa056(state, local_t2p_l6599_315fffee87_0, local_t2p_l6600_c3925d6da4_1, local_t2p_l6601_11b1616e90_2, local_t2p_l6602_7d6cf6ec0c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_53fe3fa056"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_53fe3fa056, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_53fe3fa056:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_53fe3fa056 = True
    with state._heap.frame(state, (local_t2p_l6599_315fffee87_0, local_t2p_l6600_c3925d6da4_1, local_t2p_l6601_11b1616e90_2, local_t2p_l6602_7d6cf6ec0c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6602_7d6cf6ec0c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("in")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("propValues")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f064f8c165 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f064f8c165(state, local_t2p_l6716_997ced5d00_0, local_t2p_l6717_55cf8a9348_1, local_t2p_l6718_db13ba05e1_2, local_t2p_l6719_13e19d4e62_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f064f8c165"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f064f8c165, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f064f8c165:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f064f8c165 = True
    with state._heap.frame(state, (local_t2p_l6716_997ced5d00_0, local_t2p_l6717_55cf8a9348_1, local_t2p_l6718_db13ba05e1_2, local_t2p_l6719_13e19d4e62_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6719_13e19d4e62_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("in")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("optin")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f753e93c2c = False
def fn____npm_cache_packages_e149b34141797f1bdf_f753e93c2c(state, local_t2p_l6918_6251e6737b_0, local_t2p_l6919_064c98b6c6_1, local_t2p_l6920_35c8da5f1c_2, local_t2p_l6921_ff9dd064a7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f753e93c2c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f753e93c2c, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f753e93c2c:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f753e93c2c = True
    with state._heap.frame(state, (local_t2p_l6918_6251e6737b_0, local_t2p_l6919_064c98b6c6_1, local_t2p_l6920_35c8da5f1c_2, local_t2p_l6921_ff9dd064a7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6919_064c98b6c6_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6921_ff9dd064a7_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6918_6251e6737b_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6921_ff9dd064a7_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_8b069dc20c(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ba93df94d5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ba93df94d5(state, local_t2p_l6983_184f2c9a0d_0, local_t2p_l6984_71a6c35975_1, local_t2p_l6985_b202c96768_2, local_t2p_l6986_9a064b9401_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ba93df94d5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba93df94d5, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba93df94d5:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba93df94d5 = True
    with state._heap.frame(state, (local_t2p_l6983_184f2c9a0d_0, local_t2p_l6984_71a6c35975_1, local_t2p_l6985_b202c96768_2, local_t2p_l6986_9a064b9401_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l6987_c64288fd3d_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l6987_c64288fd3d_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l6987_c64288fd3d_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "cleanRegex"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l6988_19d36c6327_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l6988_19d36c6327_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l6987_c64288fd3d_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l6988_19d36c6327_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l6989_dd85395728_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l6989_dd85395728_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l6989_dd85395728_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l6987_c64288fd3d_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6988_19d36c6327_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l6983_184f2c9a0d_0.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _roots.keep(_Vector([value_31], 1))
                            local_t2p_l6990_bd1aac7f3f_32 = _roots.bind(_Cell(value_32))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l6990_bd1aac7f3f_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                _roots.operands[0].append(value_38)
                return value_38
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f47f1d675 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f47f1d675(state, local_t2p_l7105_fb6c07b17f_0, local_t2p_l7106_fef015c9d7_1, local_t2p_l7107_13f55b085a_2, local_t2p_l7108_a5f0511182_3, local_t2p_l7109_378186fc0b_4, local_t2p_l7110_9346cdbb20_5, local_t2p_l7111_848ff13d99_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f47f1d675"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f47f1d675, unit_232313f05355, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b46ff0af19d6, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f47f1d675:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f47f1d675 = True
    with state._heap.frame(state, (local_t2p_l7105_fb6c07b17f_0, local_t2p_l7106_fef015c9d7_1, local_t2p_l7107_13f55b085a_2, local_t2p_l7108_a5f0511182_3, local_t2p_l7109_378186fc0b_4, local_t2p_l7110_9346cdbb20_5, local_t2p_l7111_848ff13d99_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("parsedArgs")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l7112_a4d5508b91_10 = value_10
                _roots.scopes[-1].append(local_t2p_l7112_a4d5508b91_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l7113_444fee84aa_14 = value_14
                _roots.scopes[-1].append(local_t2p_l7113_444fee84aa_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = local_t2p_l7112_a4d5508b91_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7105_fb6c07b17f_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_def")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("input")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                if value_26:
                    value_28 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell("parse")
                    _stmt_stack[-1].append(value_30)
                    value_31 = _Cell("parse")
                    _stmt_stack[-1].append(value_31)
                    value_32 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_29, value_30, value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = local_t2p_l7105_fb6c07b17f_0.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell("_def")
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell("input")
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_40, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = local_t2p_l7111_848ff13d99_6.get()
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _roots.keep(_Vector([value_43, value_45], 2))
                            local_t2p_l7114_18273877da_46 = _roots.bind(_Cell(value_46))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l7114_18273877da_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = _Cell("parse")
                    _stmt_stack[-1].append(value_51)
                    value_52 = _Cell(True)
                    _stmt_stack[-1].append(value_52)
                    value_53 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_33, value_35, value_50, value_51, value_52)
                    _stmt_stack[-1].append(value_53)
                    value_27 = value_53
                else:
                    value_54 = local_t2p_l7111_848ff13d99_6.get()
                    _stmt_stack[-1].append(value_54)
                    value_27 = value_54
                value_55 = _Cell(value_27)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l7113_444fee84aa_14
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_59 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(True)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_59, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l7115_890062c2b7_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l7115_890062c2b7_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l7115_890062c2b7_61
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = "apply"
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l7116_1dfa39886f_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l7116_1dfa39886f_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l7115_890062c2b7_61
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = local_t2p_l7116_1dfa39886f_68
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l7117_a0e4c9cb9a_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l7117_a0e4c9cb9a_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_76 = local_t2p_l7117_a0e4c9cb9a_74
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l7115_890062c2b7_61
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l7116_1dfa39886f_68
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_82 = local_t2p_l7106_fef015c9d7_1.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = local_t2p_l7110_9346cdbb20_5.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l7112_a4d5508b91_10
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _roots.keep(_Vector([value_83, value_85, value_89], 3))
                            local_t2p_l7118_636b69c97b_90 = _roots.bind(_Cell(value_90))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_92 = _roots.keep(local_t2p_l7118_636b69c97b_90)
                        value_93 = value_92
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = value_95
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_97)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_99 = local_t2p_l7105_fb6c07b17f_0.get()
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("_def")
                _stmt_stack[-1].append(value_101)
                value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("output")
                _stmt_stack[-1].append(value_104)
                value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                if value_107:
                    _stmt_stack.append([])
                    try:
                        value_108 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("parse")
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("parse")
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_109, value_110, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_116 = local_t2p_l7105_fb6c07b17f_0.get()
                                _stmt_stack[-1].append(value_116)
                                value_117 = _Cell(value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell("_def")
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                value_121 = _Cell("output")
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = _Cell(value_122)
                                _stmt_stack[-1].append(value_123)
                                value_124 = local_t2p_l7113_444fee84aa_14
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _roots.keep(_Vector([value_123, value_127], 2))
                                local_t2p_l7119_79fa7df389_128 = _roots.bind(_Cell(value_128))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_130 = _roots.keep(local_t2p_l7119_79fa7df389_128)
                            value_131 = value_130
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("parse")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(True)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_113, value_115, value_132, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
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
                value_136 = local_t2p_l7113_444fee84aa_14
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                _stmt_stack[-1].append(value_138)
                _roots.operands[0].append(value_138)
                return value_138
            except (_Return, _Thrown) as _stmt_error:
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
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_139)
                return value_139
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50(state, local_t2p_l7202_4bb4e1a8f4_0, local_t2p_l7203_92de603d0e_1, local_t2p_l7204_f573cb52d3_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50, unit_a28d0c353178, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50 = True
    with state._heap.frame(state, (local_t2p_l7202_4bb4e1a8f4_0, local_t2p_l7203_92de603d0e_1, local_t2p_l7204_f573cb52d3_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7204_f573cb52d3_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("parsedArgs_103028")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("parsedArgs")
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
                value_10 = local_t2p_l7204_f573cb52d3_2.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell("result_103125")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("result")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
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
                value_16 = local_t2p_l7204_f573cb52d3_2.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l7202_4bb4e1a8f4_0.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l7203_92de603d0e_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                def value_22(capture0, capture1):
                    def invoke(argument2):
                        return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_23 = capture0.get()
                        value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                        value_25 = _Cell(value_24)
                        value_26 = capture1.get()
                        value_27 = _storage._copy_e18b50ad06c684(value_26, True)
                        value_28 = _Cell(value_27)
                        return value_22(value_25, value_28)
                    return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_b97559ddc0), (state, capture0, capture1,))
                value_29 = _roots.keep(value_22(value_19, value_21))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_17, value_30)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda(state, local_t2p_l7205_5b796b286b_0, local_t2p_l7206_2ccedc7685_1, local_t2p_l7207_e220053686_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda = True
    with state._heap.frame(state, (local_t2p_l7205_5b796b286b_0, local_t2p_l7206_2ccedc7685_1, local_t2p_l7207_e220053686_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7207_e220053686_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("args_103002")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7207_e220053686_2.get()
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
                value_12 = local_t2p_l7207_e220053686_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7205_5b796b286b_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7206_2ccedc7685_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_18(value_21, value_24)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d34b52ca50), (state, capture0, capture1,))
                value_25 = _roots.keep(value_18(value_15, value_17))
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_26)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5(state, local_t2p_l7281_afab7bdab2_0, local_t2p_l7282_6e10849818_1, local_t2p_l7283_af4ad8eb8f_2, local_t2p_l7284_54bf158d98_3, local_t2p_l7285_47d0a6143a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5, unit_6b0841f9b1e1, unit_de618a50001c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e5a0f54b5 = True
    with state._heap.frame(state, (local_t2p_l7281_afab7bdab2_0, local_t2p_l7282_6e10849818_1, local_t2p_l7283_af4ad8eb8f_2, local_t2p_l7284_54bf158d98_3, local_t2p_l7285_47d0a6143a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7281_afab7bdab2_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7285_47d0a6143a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7282_6e10849818_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7283_af4ad8eb8f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7285_47d0a6143a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_de618a50001c.fn_t2p_rt_core_ts_jsArgsFrom_102063____f77b86cb42(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_27b88dab80(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_172c443841 = False
def fn____npm_cache_packages_e149b34141797f1bdf_172c443841(state, local_t2p_l7335_a1a8c9b88a_0, local_t2p_l7336_7d66dac51f_1, local_t2p_l7337_6ba8584dee_2, local_t2p_l7338_386ec58693_3, local_t2p_l7339_be8c5a9905_4, local_t2p_l7340_3bc6b82cb2_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_172c443841"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_172c443841, unit_3d0c4d3b503e, unit_73e301235121, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_172c443841:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_172c443841 = True
    with state._heap.frame(state, (local_t2p_l7335_a1a8c9b88a_0, local_t2p_l7336_7d66dac51f_1, local_t2p_l7337_6ba8584dee_2, local_t2p_l7338_386ec58693_3, local_t2p_l7339_be8c5a9905_4, local_t2p_l7340_3bc6b82cb2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l7335_a1a8c9b88a_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("innerType")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("_zod")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l7341_c89516fb78_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l7341_c89516fb78_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l7341_c89516fb78_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "run"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l7342_26c75cb0ec_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l7342_26c75cb0ec_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l7341_c89516fb78_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l7342_26c75cb0ec_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l7343_227009da12_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l7343_227009da12_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l7343_227009da12_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l7341_c89516fb78_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l7342_26c75cb0ec_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_34 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_34)
                                    local_t2p_l7344_a53074faa6_34 = value_34
                                    _roots.scopes[-1].append(local_t2p_l7344_a53074faa6_34)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l7344_a53074faa6_34
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("value")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = local_t2p_l7340_3bc6b82cb2_5.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_37, value_38, value_40)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_42 = local_t2p_l7344_a53074faa6_34
                                    value_43 = _Cell(value_42)
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell("issues")
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_45 = _Vector([], 0)
                                            local_t2p_l7345_202141966a_45 = _roots.bind(_Cell(value_45))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_47 = _roots.keep(local_t2p_l7345_202141966a_45)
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
                                value_53 = local_t2p_l7344_a53074faa6_34
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l7336_7d66dac51f_1.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _roots.keep(_Vector([value_55, value_57], 2))
                            local_t2p_l7346_86c3b3aec3_58 = _roots.bind(_Cell(value_58))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_60 = _roots.keep(local_t2p_l7346_86c3b3aec3_58)
                        value_61 = value_60
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = value_63
                _roots.operands[0].append(value_64)
                return value_64
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_088948de80 = False
def fn____npm_cache_packages_e149b34141797f1bdf_088948de80(state, local_t2p_l7372_f36578489e_0, local_t2p_l7373_1c8260c291_1, local_t2p_l7374_60ae8455b3_2, local_t2p_l7375_875fff59c1_3, local_t2p_l7376_b7dd55d66e_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_088948de80"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_088948de80, unit_31bab27ef392, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_088948de80:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_088948de80 = True
    with state._heap.frame(state, (local_t2p_l7372_f36578489e_0, local_t2p_l7373_1c8260c291_1, local_t2p_l7374_60ae8455b3_2, local_t2p_l7375_875fff59c1_3, local_t2p_l7376_b7dd55d66e_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l7377_d580c5f938_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l7377_d580c5f938_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l7377_d580c5f938_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l7378_d9980dafdb_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l7378_d9980dafdb_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l7377_d580c5f938_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l7378_d9980dafdb_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l7379_9955d505fc_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l7379_9955d505fc_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l7379_9955d505fc_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l7377_d580c5f938_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l7378_d9980dafdb_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l7375_875fff59c1_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l7376_b7dd55d66e_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l7380_fa60f7e1bd_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l7380_fa60f7e1bd_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l7375_875fff59c1_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l7381_03aa01010e_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l7381_03aa01010e_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = "parse"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l7382_10630f484e_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l7382_10630f484e_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(2.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("(payload, ctx) => {\n        return Promise.resolve(payload.value).then((inner) => def.innerType._zod.run({ value: inner, issues: [] }, ctx));\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l7376_b7dd55d66e_4.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            def value_56(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_61d9a5f457(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_57 = capture0.get()
                                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                    value_59 = _Cell(value_58)
                                    return value_56(value_59)
                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_61d9a5f457, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_61d9a5f457), (state, capture0,))
                            value_60 = _roots.keep(value_56(value_55))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l7383_d83d43a913_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l7383_d83d43a913_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l7381_03aa01010e_44
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l7382_10630f484e_47
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l7383_d83d43a913_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_65, value_67, value_69, value_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = local_t2p_l7383_d83d43a913_62
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
            except (_Return, _Thrown) as _stmt_error:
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
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc90ce52a = False
def fn____npm_cache_packages_e149b34141797f1bdf_fcc90ce52a(state, local_t2p_l7504_84541aaff8_0, local_t2p_l7505_b291fcae8a_1, local_t2p_l7506_759411ae98_2, local_t2p_l7507_61eddf488d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fcc90ce52a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc90ce52a, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc90ce52a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fcc90ce52a = True
    with state._heap.frame(state, (local_t2p_l7504_84541aaff8_0, local_t2p_l7505_b291fcae8a_1, local_t2p_l7506_759411ae98_2, local_t2p_l7507_61eddf488d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7507_61eddf488d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7504_84541aaff8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7505_b291fcae8a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7507_61eddf488d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7507_61eddf488d_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_e989b513a6(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7700038f89 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7700038f89(state, local_t2p_l7508_959b2bdb0a_0, local_t2p_l7509_bfedf1925e_1, local_t2p_l7510_fa57674f74_2, local_t2p_l7511_f57c99a949_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7700038f89"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7700038f89, unit_31bab27ef392, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7700038f89:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7700038f89 = True
    with state._heap.frame(state, (local_t2p_l7508_959b2bdb0a_0, local_t2p_l7509_bfedf1925e_1, local_t2p_l7510_fa57674f74_2, local_t2p_l7511_f57c99a949_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7509_bfedf1925e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7511_f57c99a949_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7508_959b2bdb0a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7511_f57c99a949_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7511_f57c99a949_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l7511_f57c99a949_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l7511_f57c99a949_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_19aa92e8b0(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b0904e061b = False
def fn____npm_cache_packages_e149b34141797f1bdf_b0904e061b(state, local_t2p_l7569_3d451d2de3_0, local_t2p_l7570_fa7080b290_1, local_t2p_l7571_e17f4a0b1d_2, local_t2p_l7572_8dc8dcf6a1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b0904e061b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b0904e061b, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b0904e061b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b0904e061b = True
    with state._heap.frame(state, (local_t2p_l7569_3d451d2de3_0, local_t2p_l7570_fa7080b290_1, local_t2p_l7571_e17f4a0b1d_2, local_t2p_l7572_8dc8dcf6a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7572_8dc8dcf6a1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7569_3d451d2de3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7570_fa7080b290_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7572_8dc8dcf6a1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7572_8dc8dcf6a1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_600ef90c20(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb344e1f24 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_81996afe63.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9694131484 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9694131484(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9694131484"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9694131484, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9694131484:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9694131484 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_86682f97ff.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4e2a361c5 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_be947959aa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134 = False
def fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80f04f5134 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5043feed27.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c603ec775 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e1e1f571fa.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef8d986c8c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_cc2b5f3331.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e360edb70e = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_df6864d8d8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_062db70465 = False
def fn____npm_cache_packages_e149b34141797f1bdf_062db70465(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_062db70465"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_062db70465, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_062db70465:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_062db70465 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodBigIntFormat")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_990a5bb7ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_990a5bb7ec(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_990a5bb7ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_990a5bb7ec, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_990a5bb7ec:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_990a5bb7ec = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodNever")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fafc9c6b82 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fafc9c6b82(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fafc9c6b82"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fafc9c6b82, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fafc9c6b82:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fafc9c6b82 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodUnion")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d6a65fe9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a1d6a65fe9(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a1d6a65fe9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d6a65fe9, unit_6b0841f9b1e1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d6a65fe9:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a1d6a65fe9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_8aa495be1e(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
