# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_isolate_ts_t2p__416526537d = False
def fn_vendor_loader_src_config_isolate_ts_t2p__416526537d(state, local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3):
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__416526537d"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__416526537d, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__416526537d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__416526537d = True
    with state._heap.frame(state, (local_t2p_l80_57d75c6e32_0, local_t2p_l81_ac80d6242e_1, local_t2p_l82_620cd159b2_2, local_t2p_l83_8862fa430a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l83_8862fa430a_3.get()
                        local_t2p_l84_b80febd6a6_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_7 = local_t2p_l84_b80febd6a6_5
                    value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                    _stmt_stack[-1].append(value_8)
                    value_9 = _storage._equal_1aae260824799b(value_7, value_8)
                    if value_9:
                        value_11 = False
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_10 = value_12
                    else:
                        value_13 = local_t2p_l84_b80febd6a6_5
                        value_10 = value_13
                    value_14 = _roots.keep(value_10)
                local_t2p_l85_d19e62c43f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l85_d19e62c43f_14
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_17)
                if value_18:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l81_ac80d6242e_1.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("store")
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_20, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l86_e42fdd540d_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_22)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_24 = local_t2p_l82_620cd159b2_2.get()
                                local_t2p_l87_b8501ed3b0_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_24)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l86_e42fdd540d_22
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = local_t2p_l87_b8501ed3b0_24
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_27, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l88_53a4f681e3_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_30)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_32 = local_t2p_l88_53a4f681e3_30
                                value_33 = value_32.tag
                                value_34 = value_33 == 0
                                value_35 = value_34
                                if not value_34:
                                    value_36 = local_t2p_l88_53a4f681e3_30
                                    value_37 = value_36.tag
                                    value_38 = value_37 == 1
                                    value_35 = value_38
                                if value_35:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_40 = _Cell("Symbol")
                                            _stmt_stack[-1].append(value_40)
                                            value_41 = _Cell(True)
                                            _stmt_stack[-1].append(value_41)
                                            value_42 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_40, value_41)
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(value_42)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(value_44)
                                            _stmt_stack[-1].append(value_45)
                                            def value_46():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_47 = ""
                                                        value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_47,))
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = _Cell(value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                        value_50 = local_t2p_l82_620cd159b2_2.get()
                                                        _stmt_stack[-1].append(value_50)
                                                        value_51 = _Cell(value_50)
                                                        _stmt_stack[-1].append(value_51)
                                                        value_52 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_49, value_53)
                                                        _stmt_stack[-1].append(value_54)
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = ""
                                                        value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_56,))
                                                        _stmt_stack[-1].append(value_57)
                                                        value_58 = _Cell(value_57)
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = local_t2p_l81_ac80d6242e_1.get()
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = _Cell(value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        value_61 = _Cell("suffix")
                                                        _stmt_stack[-1].append(value_61)
                                                        value_62 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_60, value_61)
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_63)
                                                        _stmt_stack[-1].append(value_64)
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = ""
                                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_66,))
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = _Cell(value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_65, value_68)
                                                        _stmt_stack[-1].append(value_69)
                                                        value_70 = _Cell(value_69)
                                                        _stmt_stack[-1].append(value_70)
                                                        value_71 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_58, value_70)
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_55, value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _roots.keep(_Vector([value_74], 1))
                                                        local_t2p_l89_8ab40717a2_75 = _roots.bind(_Cell(value_75))
                                                    value_77 = _roots.keep(local_t2p_l89_8ab40717a2_75)
                                                    value_78 = value_77
                                                return value_78
                                            value_79 = _roots.keep(value_46())
                                            value_80 = _Cell(value_79)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = _Cell("Symbol")
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(True)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_43, value_45, value_80, value_81, value_82)
                                            _stmt_stack[-1].append(value_83)
                                            local_t2p_l90_7eadb0def4_83 = value_83
                                            _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_83)
                                        _stmt_stack.append([])
                                        try:
                                            value_85 = local_t2p_l86_e42fdd540d_22
                                            value_86 = _Cell(value_85)
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = local_t2p_l87_b8501ed3b0_24
                                            value_88 = _Cell(value_87)
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = local_t2p_l90_7eadb0def4_83
                                            value_90 = _Cell(value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(True)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_347195____79528ce6e8(state, value_86, value_88, value_90, value_91)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_93 = local_t2p_l90_7eadb0def4_83
                                        value_94 = value_93
                                    value_39 = value_94
                                else:
                                    value_95 = local_t2p_l88_53a4f681e3_30
                                    value_39 = value_95
                                value_96 = _roots.keep(value_39)
                            value_97 = _roots.keep(value_96)
                        _roots.operands[0].append(value_97)
                        return value_97
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_98 = local_t2p_l81_ac80d6242e_1.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell("store")
                                _stmt_stack[-1].append(value_100)
                                value_101 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_99, value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = local_t2p_l82_620cd159b2_2.get()
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_102, value_104)
                                _stmt_stack[-1].append(value_105)
                                local_t2p_l91_73f9084c56_105 = value_105
                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_105)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_107 = local_t2p_l91_73f9084c56_105
                            value_108 = value_107.tag
                            value_109 = value_108 == 0
                            value_110 = value_109
                            if not value_109:
                                value_111 = local_t2p_l91_73f9084c56_105
                                value_112 = value_111.tag
                                value_113 = value_112 == 1
                                value_110 = value_113
                            if value_110:
                                value_115 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_115)
                                value_116 = _Cell(True)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_115, value_116)
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                _stmt_stack[-1].append(value_119)
                                value_120 = _Cell(value_119)
                                _stmt_stack[-1].append(value_120)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_121 = ""
                                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_121,))
                                        _stmt_stack[-1].append(value_122)
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l82_620cd159b2_2.get()
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        value_126 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = _Cell(value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_123, value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = _Cell(value_128)
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = ""
                                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_130,))
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _Cell(value_131)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = local_t2p_l81_ac80d6242e_1.get()
                                        _stmt_stack[-1].append(value_133)
                                        value_134 = _Cell(value_133)
                                        _stmt_stack[-1].append(value_134)
                                        value_135 = _Cell("suffix")
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_134, value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = _Cell(value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsTemplateText_160148____7fa6156114(state, value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = ""
                                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_140,))
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_139, value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_132, value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsAdd_361542____8fdc432ddb(state, value_129, value_146)
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = _roots.keep(_Vector([value_148], 1))
                                        local_t2p_l92_887e886a3b_149 = _roots.bind(_Cell(value_149))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_151 = _roots.keep(local_t2p_l92_887e886a3b_149)
                                    value_152 = value_151
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(True)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsCallSource_90095____9e7a3d4205(state, value_118, value_120, value_153, value_154, value_155)
                                _stmt_stack[-1].append(value_156)
                                value_114 = value_156
                            else:
                                value_157 = local_t2p_l91_73f9084c56_105
                                value_114 = value_157
                            value_158 = _roots.keep(value_114)
                        _roots.operands[0].append(value_158)
                        return value_158
                    except (_Return, _Thrown) as _stmt_error:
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
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_159)
                return value_159
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc74530816 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__cc74530816(state, local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__cc74530816"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc74530816, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc74530816:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__cc74530816 = True
    with state._heap.frame(state, (local_t2p_l220_e44eb8cb0e_0, local_t2p_l221_d6c300ab65_1, local_t2p_l222_6f0d581dde_2, local_t2p_l223_5ab93ccfa9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l223_5ab93ccfa9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("entry_2600")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("ctx")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsGet_38895____f78c9a5243(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l221_d6c300ab65_1.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l223_5ab93ccfa9_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("name_4885")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCell_4869____fdabf40607(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsGetKey_351463____b40b9890a0(state, value_16, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsDeleteKeyMode_347670____0bb05c42fe(state, value_12, value_25, value_26)
                value_28 = value_27
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_28,))
                _stmt_stack[-1].append(value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = local_t2p_l223_5ab93ccfa9_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l220_e44eb8cb0e_0.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l221_d6c300ab65_1.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l222_6f0d581dde_2.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                def value_38(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_39 = capture0.get()
                        value_40 = _storage._copy_1aae260824799b(value_39, True)
                        value_41 = _Cell(value_40)
                        value_42 = capture1.get()
                        value_43 = _Cell(value_42)
                        value_44 = capture2.get()
                        value_45 = _Cell(value_44)
                        return value_38(value_41, value_43, value_45)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493), (state, capture0, capture1, capture2,))
                value_46 = _roots.keep(value_38(value_33, value_35, value_37))
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_31, value_47)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__f03e39e9cf = False
def fn_vendor_loader_src_config_isolate_ts_t2p__f03e39e9cf(state, local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__f03e39e9cf"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f03e39e9cf, unit_5e7fb6711d90, unit_a28d0c353178, unit_eb829ee37b31
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f03e39e9cf:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__f03e39e9cf = True
    with state._heap.frame(state, (local_t2p_l252_8ef0626be3_0, local_t2p_l253_976a7ba71d_1, local_t2p_l254_9eb1c5a67d_2, local_t2p_l255_f3b5395029_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l255_f3b5395029_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l255_f3b5395029_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("@t2:async:4874:5008:forIn")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsForInValue_313905____e6547781fd(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l255_f3b5395029_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l252_8ef0626be3_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l253_976a7ba71d_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l254_9eb1c5a67d_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__7def19ba25(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_1aae260824799b(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        return value_23(value_26, value_28, value_30)
                    return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__7def19ba25, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__7def19ba25), (state, capture0, capture1, capture2,))
                value_31 = _roots.keep(value_23(value_18, value_20, value_22))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885(state, local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l267_652bd99482_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885, unit_978244ecfe9e, unit_a28d0c353178, unit_ea9546d6fc02
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_0 as unit_ea9546d6fc02
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__5784f83885 = True
    with state._heap.frame(state, (local_t2p_l264_f5e4a8caf5_0, local_t2p_l265_b22032509d_1, local_t2p_l266_fee92970db_2, local_t2p_l267_652bd99482_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l267_652bd99482_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:4874:5008:forIn")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l267_652bd99482_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForInStart_309527____2c8706e1d6(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_6, value_7, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l267_652bd99482_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l264_f5e4a8caf5_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l265_b22032509d_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l266_fee92970db_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                def value_23(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_24 = capture0.get()
                        value_25 = _storage._copy_1aae260824799b(value_24, True)
                        value_26 = _Cell(value_25)
                        value_27 = capture1.get()
                        value_28 = _Cell(value_27)
                        value_29 = capture2.get()
                        value_30 = _Cell(value_29)
                        return value_23(value_26, value_28, value_30)
                    return _Function(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493, invoke, clone, state._function_code(unit_ea9546d6fc02.fn_vendor_loader_src_config_isolate_ts_t2p__c950503493), (state, capture0, capture1, capture2,))
                value_31 = _roots.keep(value_23(value_18, value_20, value_22))
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_32)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800(state, local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, local_t2p_l351_b2d5fd1391_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800, unit_5e7fb6711d90, unit_a28d0c353178, unit_b9779561961f, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_3 as unit_5e7fb6711d90
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_d as unit_b9779561961f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__8836ca3800 = True
    with state._heap.frame(state, (local_t2p_l348_5ae7dcd2e8_0, local_t2p_l349_5e2d6d5316_1, local_t2p_l350_8dda48208b_2, local_t2p_l351_b2d5fd1391_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l351_b2d5fd1391_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsTruthy_133211____8c97211726(state, value_8)
                if value_9:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l351_b2d5fd1391_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = local_t2p_l348_5ae7dcd2e8_0.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l349_5e2d6d5316_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l350_8dda48208b_2.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        def value_18(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__cd8bae1f6d(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_19 = capture0.get()
                                value_20 = _storage._copy_1aae260824799b(value_19, True)
                                value_21 = _Cell(value_20)
                                value_22 = capture1.get()
                                value_23 = _Cell(value_22)
                                value_24 = capture2.get()
                                value_25 = _Cell(value_24)
                                return value_18(value_21, value_23, value_25)
                            return _Function(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__cd8bae1f6d, invoke, clone, state._function_code(unit_5e7fb6711d90.fn_vendor_loader_src_config_isolate_ts_t2p__cd8bae1f6d), (state, capture0, capture1, capture2,))
                        value_26 = _roots.keep(value_18(value_13, value_15, value_17))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_27)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_29 = local_t2p_l351_b2d5fd1391_3.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l348_5ae7dcd2e8_0.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l349_5e2d6d5316_1.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = local_t2p_l350_8dda48208b_2.get()
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        def value_37(capture0, capture1, capture2):
                            def invoke(argument3):
                                return unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7(state, capture0, capture1, capture2, _Cell(argument3))
                            def clone():
                                value_38 = capture0.get()
                                value_39 = _storage._copy_1aae260824799b(value_38, True)
                                value_40 = _Cell(value_39)
                                value_41 = capture1.get()
                                value_42 = _Cell(value_41)
                                value_43 = capture2.get()
                                value_44 = _Cell(value_43)
                                return value_37(value_40, value_42, value_44)
                            return _Function(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7, invoke, clone, state._function_code(unit_b9779561961f.fn_vendor_loader_src_config_isolate_ts_t2p__43e5fbe7b7), (state, capture0, capture1, capture2,))
                        value_45 = _roots.keep(value_37(value_32, value_34, value_36))
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_30, value_46)
                    except (_Return, _Thrown) as _stmt_error:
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0 = False
def fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0(state, local_t2p_l521_fb7dbd9e24_0, local_t2p_l522_60f1e343f3_1, local_t2p_l523_dc52ff6926_2, local_t2p_l524_fe15ee999e_3) -> None:
    "Generated function: fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0"
    global _linked_fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0, unit_0855831083a6, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0:
        from harness._translated.units.vendor.loader.src.config.isolate_6513197081.functions import part_2 as unit_0855831083a6
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_isolate_ts_t2p__afaccd30e0 = True
    with state._heap.frame(state, (local_t2p_l521_fb7dbd9e24_0, local_t2p_l522_60f1e343f3_1, local_t2p_l523_dc52ff6926_2, local_t2p_l524_fe15ee999e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l524_fe15ee999e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("fiber_3402")
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l524_fe15ee999e_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_6, value_7, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l524_fe15ee999e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l521_fb7dbd9e24_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l522_60f1e343f3_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l523_dc52ff6926_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__76e49744ca(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_1aae260824799b(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _Cell(value_25)
                        value_27 = capture2.get()
                        value_28 = _Cell(value_27)
                        return value_21(value_24, value_26, value_28)
                    return _Function(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__76e49744ca, invoke, clone, state._function_code(unit_0855831083a6.fn_vendor_loader_src_config_isolate_ts_t2p__76e49744ca), (state, capture0, capture1, capture2,))
                value_29 = _roots.keep(value_21(value_16, value_18, value_20))
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_30)
            except (_Return, _Thrown) as _stmt_error:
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
