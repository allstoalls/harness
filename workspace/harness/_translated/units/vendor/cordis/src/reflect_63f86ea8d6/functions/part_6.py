# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693 = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693(state, local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2, local_t2p_l266_fee92970db_3, local_t2p_l267_652bd99482_4, local_t2p_l268_7121389634_5, local_t2p_l269_2fffba3d24_6, local_t2p_l270_e75ef8568a_7):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693, unit_17c2fe8cd71e, unit_232313f05355, unit_4d89f1d7a209, unit_5b13a77dc822, unit_5f1acd6a945c, unit_621a3ceec29a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_abed5a0c2429, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_2 as unit_17c2fe8cd71e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_9883_eefcf1f693 = True
    with state._heap.frame(state, (local_t2p_l263_8a9df07565_0, local_t2p_l264_f5e4a8caf5_1, local_t2p_l265_b22032509d_2, local_t2p_l266_fee92970db_3, local_t2p_l267_652bd99482_4, local_t2p_l268_7121389634_5, local_t2p_l269_2fffba3d24_6, local_t2p_l270_e75ef8568a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("name")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l271_bf8de92c10_11 = value_11
                _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("error")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l272_de3e04135b_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("def")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l273_599ca134c8_19 = value_19
                _roots.scopes[-1].append(local_t2p_l273_599ca134c8_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("vendor_cordis_src_reflect_ts:4118")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(True)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                def value_27():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_27()
                    return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_77f898f501), (state, ))
                value_28 = _roots.keep(value_27())
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_21, value_22, value_23, value_24, value_25, value_26, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                with _roots.heap.scope_context:
                    try:
                        value_34 = local_t2p_l268_7121389634_5.get()
                        value_35 = _Cell(value_34)
                        value_36 = _Vector([value_35], 1)
                        local_t2p_l274_814c01004e_36 = _roots.bind(_Cell(value_36))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l274_814c01004e_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell("isSpecialProperty")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(True)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_31, value_33, value_40, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                if value_45:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_46 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(True)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l275_13f950b6f8_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_48)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l275_13f950b6f8_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = "set"
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                                _stmt_stack[-1].append(value_55)
                                local_t2p_l276_55f02fefb6_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l276_55f02fefb6_55)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l275_13f950b6f8_48
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l276_55f02fefb6_55
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l277_0aa4415d08_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l277_0aa4415d08_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = local_t2p_l277_0aa4415d08_61
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l275_13f950b6f8_48
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l276_55f02fefb6_55
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            with _roots.heap.scope_context:
                                try:
                                    value_69 = local_t2p_l267_652bd99482_4.get()
                                    value_70 = _Cell(value_69)
                                    value_71 = local_t2p_l268_7121389634_5.get()
                                    value_72 = _Cell(value_71)
                                    value_73 = local_t2p_l269_2fffba3d24_6.get()
                                    value_74 = _Cell(value_73)
                                    value_75 = local_t2p_l270_e75ef8568a_7.get()
                                    value_76 = _Cell(value_75)
                                    value_77 = _Vector([value_70, value_72, value_74, value_76], 4)
                                    local_t2p_l278_ed361bf816_77 = _roots.bind(_Cell(value_77))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_79 = _roots.keep(local_t2p_l278_ed361bf816_77)
                                value_80 = value_79
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = value_82
                        raise _Return(value_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_84 = local_t2p_l271_bf8de92c10_11
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_89)
                value_90 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_87, value_88, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                with _roots.heap.scope_context:
                    try:
                        value_94 = local_t2p_l268_7121389634_5.get()
                        value_95 = _Cell(value_94)
                        value_96 = _Vector([value_95], 1)
                        local_t2p_l279_6d31a1df08_96 = _roots.bind(_Cell(value_96))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_98 = _roots.keep(local_t2p_l279_6d31a1df08_96)
                    value_99 = value_98
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell("normalizeServiceName")
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(True)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_91, value_93, value_100, value_101, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_85, value_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = local_t2p_l272_de3e04135b_15.get()
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("vendor_cordis_src_reflect_ts:3809")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("createAccessError")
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
                        return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_114()
                    return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_3db376bd3c), (state, ))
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
                    _stmt_stack.append([])
                    try:
                        value_121 = "cannot set property \""
                        value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l271_bf8de92c10_11
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = "\" without provide"
                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_129, value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_123, value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _roots.keep(_Vector([value_136], 1))
                        local_t2p_l280_ccb2842d97_137 = _roots.bind(_Cell(value_137))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_139 = _roots.keep(local_t2p_l280_ccb2842d97_137)
                    value_140 = value_139
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("createAccessError")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(True)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_118, value_120, value_141, value_142, value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_107, value_145)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_147 = local_t2p_l273_599ca134c8_19
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = local_t2p_l267_652bd99482_4.get()
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("reflect")
                _stmt_stack[-1].append(value_151)
                value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell("props")
                _stmt_stack[-1].append(value_154)
                value_155 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_153, value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l271_bf8de92c10_11
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_156, value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_148, value_162)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_164 = local_t2p_l273_599ca134c8_19
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_167)
                value_169 = not (value_168)
                value_170 = value_169
                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                if value_173:
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l270_e75ef8568a_7.get()
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("fiber")
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_175, value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell("runtime")
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_178, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_181)
                        value_183 = not (value_182)
                        value_184 = value_183
                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_184,))
                        _stmt_stack[-1].append(value_185)
                        value_186 = _Cell(value_185)
                        _stmt_stack[-1].append(value_186)
                        value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_186)
                        if value_187:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_188 = _Cell("Reflect")
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell(True)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_188, value_189)
                                        _stmt_stack[-1].append(value_190)
                                        local_t2p_l281_864fd093f5_190 = value_190
                                        _roots.scopes[-1].append(local_t2p_l281_864fd093f5_190)
                                    with _roots.heap.statement_context:
                                        value_192 = local_t2p_l281_864fd093f5_190
                                        value_193 = _Cell(value_192)
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = "set"
                                        value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                                        _stmt_stack[-1].append(value_195)
                                        value_196 = _Cell(value_195)
                                        _stmt_stack[-1].append(value_196)
                                        value_197 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_193, value_196)
                                        _stmt_stack[-1].append(value_197)
                                        local_t2p_l282_eccd916f33_197 = value_197
                                        _roots.scopes[-1].append(local_t2p_l282_eccd916f33_197)
                                    with _roots.heap.statement_context:
                                        value_199 = local_t2p_l281_864fd093f5_190
                                        value_200 = _Cell(value_199)
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = local_t2p_l282_eccd916f33_197
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_200, value_202)
                                        _stmt_stack[-1].append(value_203)
                                        local_t2p_l283_a60f7df81f_203 = value_203
                                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_203)
                                    value_205 = local_t2p_l283_a60f7df81f_203
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = local_t2p_l281_864fd093f5_190
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = local_t2p_l282_eccd916f33_197
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_211 = local_t2p_l267_652bd99482_4.get()
                                            value_212 = _Cell(value_211)
                                            value_213 = local_t2p_l268_7121389634_5.get()
                                            value_214 = _Cell(value_213)
                                            value_215 = local_t2p_l269_2fffba3d24_6.get()
                                            value_216 = _Cell(value_215)
                                            value_217 = local_t2p_l270_e75ef8568a_7.get()
                                            value_218 = _Cell(value_217)
                                            value_219 = _Vector([value_212, value_214, value_216, value_218], 4)
                                            local_t2p_l284_dfa7d30a39_219 = _roots.bind(_Cell(value_219))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_221 = _roots.keep(local_t2p_l284_dfa7d30a39_219)
                                        value_222 = value_221
                                    value_223 = _Cell(value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_206, value_208, value_210, value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = value_224
                                raise _Return(value_225)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_226 = _Cell("vendor_cordis_src_reflect_ts:3470")
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell("enhanceAccessError")
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(1.0)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell("")
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(True)
                        _stmt_stack[-1].append(value_230)
                        value_231 = _Cell(True)
                        _stmt_stack[-1].append(value_231)
                        def value_232():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_232()
                            return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b), (state, ))
                        value_233 = _roots.keep(value_232())
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_226, value_227, value_228, value_229, value_230, value_231, value_234)
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_239 = local_t2p_l272_de3e04135b_15.get()
                                _stmt_stack[-1].append(value_239)
                                value_240 = _Cell(value_239)
                                _stmt_stack[-1].append(value_240)
                                value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                value_243 = _roots.keep(_Vector([value_242], 1))
                                local_t2p_l285_2425caa580_243 = _roots.bind(_Cell(value_243))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_245 = _roots.keep(local_t2p_l285_2425caa580_243)
                            value_246 = value_245
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell("enhanceAccessError")
                        _stmt_stack[-1].append(value_248)
                        value_249 = _Cell(True)
                        _stmt_stack[-1].append(value_249)
                        value_250 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_236, value_238, value_247, value_248, value_249)
                        _stmt_stack[-1].append(value_250)
                        raise _Thrown("_exception_e18b50ad06c684", value_250, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_251 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_253 = local_t2p_l273_599ca134c8_19
                            value_254 = _Cell(value_253)
                            _stmt_stack[-1].append(value_254)
                            value_255 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = _Cell(value_255)
                            _stmt_stack[-1].append(value_256)
                            value_257 = _Cell("type")
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_256, value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = "accessor"
                            value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
                            _stmt_stack[-1].append(value_261)
                            value_262 = _Cell(value_261)
                            _stmt_stack[-1].append(value_262)
                            value_263 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_259, value_262)
                            value_264 = value_263
                            value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_264,))
                            _stmt_stack[-1].append(value_265)
                            value_266 = _Cell(value_265)
                            _stmt_stack[-1].append(value_266)
                            value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_266)
                            if value_267:
                                _stmt_stack.append([])
                                try:
                                    value_268 = local_t2p_l273_599ca134c8_19
                                    value_269 = _Cell(value_268)
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = _Cell(value_270)
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = _Cell("set")
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_271, value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_274)
                                    value_276 = not (value_275)
                                    value_277 = value_276
                                    value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_277,))
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = _Cell(value_278)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_279)
                                    if value_280:
                                        def value_281():
                                            with _roots.heap.statement_context:
                                                value_282 = False
                                                value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_282,))
                                                _stmt_stack[-1].append(value_283)
                                                raise _Return(value_283)
                                        value_281()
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
                                        with _roots.heap.statement_context:
                                            value_284 = local_t2p_l273_599ca134c8_19
                                            value_285 = _Cell(value_284)
                                            _stmt_stack[-1].append(value_285)
                                            value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                            _stmt_stack[-1].append(value_286)
                                            value_287 = _Cell(value_286)
                                            _stmt_stack[-1].append(value_287)
                                            value_288 = _Cell("set")
                                            _stmt_stack[-1].append(value_288)
                                            value_289 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_287, value_288)
                                            _stmt_stack[-1].append(value_289)
                                            local_t2p_l286_8dc26dbca8_289 = value_289
                                            _roots.scopes[-1].append(local_t2p_l286_8dc26dbca8_289)
                                        with _roots.heap.statement_context:
                                            value_291 = local_t2p_l286_8dc26dbca8_289
                                            value_292 = _Cell(value_291)
                                            _stmt_stack[-1].append(value_292)
                                            value_293 = "call"
                                            value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
                                            _stmt_stack[-1].append(value_294)
                                            value_295 = _Cell(value_294)
                                            _stmt_stack[-1].append(value_295)
                                            value_296 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_292, value_295)
                                            _stmt_stack[-1].append(value_296)
                                            local_t2p_l287_01dde00aec_296 = value_296
                                            _roots.scopes[-1].append(local_t2p_l287_01dde00aec_296)
                                        with _roots.heap.statement_context:
                                            value_298 = local_t2p_l286_8dc26dbca8_289
                                            value_299 = _Cell(value_298)
                                            _stmt_stack[-1].append(value_299)
                                            value_300 = local_t2p_l287_01dde00aec_296
                                            value_301 = _Cell(value_300)
                                            _stmt_stack[-1].append(value_301)
                                            value_302 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_299, value_301)
                                            _stmt_stack[-1].append(value_302)
                                            local_t2p_l288_8122bdc4d3_302 = value_302
                                            _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_302)
                                        value_304 = local_t2p_l288_8122bdc4d3_302
                                        value_305 = _Cell(value_304)
                                        _stmt_stack[-1].append(value_305)
                                        value_306 = local_t2p_l286_8dc26dbca8_289
                                        value_307 = _Cell(value_306)
                                        _stmt_stack[-1].append(value_307)
                                        value_308 = local_t2p_l287_01dde00aec_296
                                        value_309 = _Cell(value_308)
                                        _stmt_stack[-1].append(value_309)
                                        def value_310():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_311 = local_t2p_l270_e75ef8568a_7.get()
                                                    _stmt_stack[-1].append(value_311)
                                                    value_312 = _Cell(value_311)
                                                    _stmt_stack[-1].append(value_312)
                                                    value_313 = local_t2p_l269_2fffba3d24_6.get()
                                                    _stmt_stack[-1].append(value_313)
                                                    value_314 = _Cell(value_313)
                                                    _stmt_stack[-1].append(value_314)
                                                    value_315 = local_t2p_l270_e75ef8568a_7.get()
                                                    _stmt_stack[-1].append(value_315)
                                                    value_316 = _Cell(value_315)
                                                    _stmt_stack[-1].append(value_316)
                                                    value_317 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                                                    _stmt_stack[-1].append(value_317)
                                                    value_318 = _Cell(value_317)
                                                    _stmt_stack[-1].append(value_318)
                                                    value_319 = _Cell("symbols")
                                                    _stmt_stack[-1].append(value_319)
                                                    value_320 = _Cell("symbols")
                                                    _stmt_stack[-1].append(value_320)
                                                    value_321 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_318, value_319, value_320)
                                                    _stmt_stack[-1].append(value_321)
                                                    value_322 = _Cell(value_321)
                                                    _stmt_stack[-1].append(value_322)
                                                    value_323 = _Cell("receiver")
                                                    _stmt_stack[-1].append(value_323)
                                                    value_324 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_322, value_323)
                                                    _stmt_stack[-1].append(value_324)
                                                    value_325 = _Cell(value_324)
                                                    _stmt_stack[-1].append(value_325)
                                                    value_326 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_316, value_325)
                                                    _stmt_stack[-1].append(value_326)
                                                    value_327 = _Cell(value_326)
                                                    _stmt_stack[-1].append(value_327)
                                                    value_328 = local_t2p_l272_de3e04135b_15.get()
                                                    _stmt_stack[-1].append(value_328)
                                                    value_329 = _Cell(value_328)
                                                    _stmt_stack[-1].append(value_329)
                                                    value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329)
                                                    _stmt_stack[-1].append(value_330)
                                                    value_331 = _Cell(value_330)
                                                    _stmt_stack[-1].append(value_331)
                                                    value_332 = _roots.keep(_Vector([value_312, value_314, value_327, value_331], 4))
                                                    local_t2p_l289_4cb4af9464_332 = _roots.bind(_Cell(value_332))
                                                value_334 = _roots.keep(local_t2p_l289_4cb4af9464_332)
                                                value_335 = value_334
                                            return value_335
                                        value_336 = _roots.keep(value_310())
                                        value_337 = _Cell(value_336)
                                        _stmt_stack[-1].append(value_337)
                                        value_338 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_305, value_307, value_309, value_337)
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = value_338
                                    raise _Return(value_339)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_340 = local_t2p_l270_e75ef8568a_7.get()
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = _Cell("events")
                                    _stmt_stack[-1].append(value_342)
                                    value_343 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_341, value_342)
                                    _stmt_stack[-1].append(value_343)
                                    local_t2p_l290_3751000242_343 = value_343
                                    _roots.scopes[-1].append(local_t2p_l290_3751000242_343)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_345 = local_t2p_l290_3751000242_343
                                    value_346 = _Cell(value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = "waterfall"
                                    value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_346, value_349)
                                    _stmt_stack[-1].append(value_350)
                                    local_t2p_l291_5809a249c8_350 = value_350
                                    _roots.scopes[-1].append(local_t2p_l291_5809a249c8_350)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_352 = local_t2p_l290_3751000242_343
                                    value_353 = _Cell(value_352)
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = local_t2p_l291_5809a249c8_350
                                    value_355 = _Cell(value_354)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_353, value_355)
                                    _stmt_stack[-1].append(value_356)
                                    local_t2p_l292_88a9b18506_356 = value_356
                                    _roots.scopes[-1].append(local_t2p_l292_88a9b18506_356)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_358 = local_t2p_l292_88a9b18506_356
                                value_359 = _Cell(value_358)
                                _stmt_stack[-1].append(value_359)
                                value_360 = local_t2p_l290_3751000242_343
                                value_361 = _Cell(value_360)
                                _stmt_stack[-1].append(value_361)
                                value_362 = local_t2p_l291_5809a249c8_350
                                value_363 = _Cell(value_362)
                                _stmt_stack[-1].append(value_363)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_364 = "internal/set"
                                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_364,))
                                        _stmt_stack[-1].append(value_365)
                                        value_366 = _Cell(value_365)
                                        _stmt_stack[-1].append(value_366)
                                        value_367 = local_t2p_l270_e75ef8568a_7.get()
                                        _stmt_stack[-1].append(value_367)
                                        value_368 = _Cell(value_367)
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = local_t2p_l271_bf8de92c10_11
                                        value_370 = _Cell(value_369)
                                        _stmt_stack[-1].append(value_370)
                                        value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                        _stmt_stack[-1].append(value_371)
                                        value_372 = _Cell(value_371)
                                        _stmt_stack[-1].append(value_372)
                                        value_373 = local_t2p_l269_2fffba3d24_6.get()
                                        _stmt_stack[-1].append(value_373)
                                        value_374 = _Cell(value_373)
                                        _stmt_stack[-1].append(value_374)
                                        value_375 = local_t2p_l272_de3e04135b_15.get()
                                        _stmt_stack[-1].append(value_375)
                                        value_376 = _Cell(value_375)
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_376)
                                        _stmt_stack[-1].append(value_377)
                                        value_378 = _Cell(value_377)
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = _Cell("")
                                        _stmt_stack[-1].append(value_379)
                                        value_380 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = _Cell("")
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = _Cell(False)
                                        _stmt_stack[-1].append(value_382)
                                        value_383 = _Cell(True)
                                        _stmt_stack[-1].append(value_383)
                                        value_384 = local_t2p_l263_8a9df07565_0.get()
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = _Cell(value_384)
                                        _stmt_stack[-1].append(value_385)
                                        value_386 = local_t2p_l269_2fffba3d24_6.get()
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = _Cell(value_386)
                                        _stmt_stack[-1].append(value_387)
                                        value_388 = local_t2p_l270_e75ef8568a_7.get()
                                        _stmt_stack[-1].append(value_388)
                                        value_389 = _Cell(value_388)
                                        _stmt_stack[-1].append(value_389)
                                        value_390 = local_t2p_l271_bf8de92c10_11
                                        value_391 = _Cell(value_390)
                                        _stmt_stack[-1].append(value_391)
                                        value_392 = local_t2p_l272_de3e04135b_15.get()
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = _Cell(value_392)
                                        _stmt_stack[-1].append(value_393)
                                        def value_394(capture0, capture1, capture2, capture3, capture4):
                                            def invoke(argument5, argument6, argument7, argument8):
                                                return unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                            def clone():
                                                value_395 = capture0.get()
                                                value_396 = _Cell(value_395)
                                                value_397 = capture1.get()
                                                value_398 = _storage._copy_e18b50ad06c684(value_397, True)
                                                value_399 = _Cell(value_398)
                                                value_400 = capture2.get()
                                                value_401 = _storage._copy_e18b50ad06c684(value_400, True)
                                                value_402 = _Cell(value_401)
                                                value_403 = capture3.get()
                                                value_404 = _Cell(value_403)
                                                value_405 = capture4.get()
                                                value_406 = _Cell(value_405)
                                                return value_394(value_396, value_399, value_402, value_404, value_406)
                                            return _Function(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006, invoke, clone, state._function_code(unit_17c2fe8cd71e.fn_vendor_cordis_src_reflect_ts_t2p_call_10_1d779a4006), (state, capture0, capture1, capture2, capture3, capture4,))
                                        value_407 = _roots.keep(value_394(value_385, value_387, value_389, value_391, value_393))
                                        value_408 = _Cell(value_407)
                                        _stmt_stack[-1].append(value_408)
                                        value_409 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_379, value_380, value_381, value_382, value_383, value_408)
                                        _stmt_stack[-1].append(value_409)
                                        value_410 = _Cell(value_409)
                                        _stmt_stack[-1].append(value_410)
                                        value_411 = _roots.keep(_Vector([value_366, value_368, value_372, value_374, value_378, value_410], 6))
                                        local_t2p_l293_f687b2b006_411 = _roots.bind(_Cell(value_411))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_413 = _roots.keep(local_t2p_l293_f687b2b006_411)
                                    value_414 = value_413
                                value_415 = _Cell(value_414)
                                _stmt_stack[-1].append(value_415)
                                value_416 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_359, value_361, value_363, value_415)
                                _stmt_stack[-1].append(value_416)
                                value_417 = value_416
                            raise _Return(value_417)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_252:
                        if value_252.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l294_45012bf809_417 = _roots.bind(_Cell(value_252.value))
                                _stmt_stack.append([])
                                try:
                                    value_419 = local_t2p_l294_45012bf809_417.get()
                                    _stmt_stack[-1].append(value_419)
                                    value_420 = _Cell(value_419)
                                    _stmt_stack[-1].append(value_420)
                                    value_421 = local_t2p_l272_de3e04135b_15.get()
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = _Cell(value_421)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_422)
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = _Cell(value_423)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_420, value_424)
                                    value_426 = value_425
                                    value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_426,))
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = _Cell(value_427)
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_428)
                                    if value_429:
                                        value_431 = _Cell("vendor_cordis_src_reflect_ts:3470")
                                        _stmt_stack[-1].append(value_431)
                                        value_432 = _Cell("enhanceAccessError")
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
                                                return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_437()
                                            return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_call_ve_5c0888748b), (state, ))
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
                                        def value_444():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_445 = local_t2p_l294_45012bf809_417.get()
                                                    value_446 = _Cell(value_445)
                                                    value_447 = _Vector([value_446], 1)
                                                    local_t2p_l295_2000fa4f39_447 = _roots.bind(_Cell(value_447))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_449 = _roots.keep(local_t2p_l295_2000fa4f39_447)
                                                value_450 = value_449
                                            return value_450
                                        value_451 = _roots.keep(value_444())
                                        value_452 = _Cell(value_451)
                                        _stmt_stack[-1].append(value_452)
                                        value_453 = _Cell("enhanceAccessError")
                                        _stmt_stack[-1].append(value_453)
                                        value_454 = _Cell(True)
                                        _stmt_stack[-1].append(value_454)
                                        value_455 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_441, value_443, value_452, value_453, value_454)
                                        _stmt_stack[-1].append(value_455)
                                        value_430 = value_455
                                    else:
                                        value_456 = local_t2p_l294_45012bf809_417.get()
                                        _stmt_stack[-1].append(value_456)
                                        value_430 = value_456
                                    raise _Thrown("_exception_e18b50ad06c684", value_430, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_252:
                    value_251 = value_252
                if not isinstance(value_251, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_251):
                            pass
                    except BaseException as value_252:
                        value_251 = value_252
                if value_251 is not None:
                    raise value_251
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_457 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_457)
                raise _Return(value_457)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49(state, local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3, local_t2p_l321_fbd27d887b_4):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49, unit_7e146a847f0c, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_10_c2963b2e49 = True
    with state._heap.frame(state, (local_t2p_l317_421895d534_0, local_t2p_l318_9016ab678c_1, local_t2p_l319_55f9447d0a_2, local_t2p_l320_011cf9de93_3, local_t2p_l321_fbd27d887b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l317_421895d534_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l321_fbd27d887b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l318_9016ab678c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l319_55f9447d0a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l321_fbd27d887b_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l321_fbd27d887b_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_fn_1076_59c4e6b488(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e = False
def fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e(state, local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2, local_t2p_l372_e9c71ca793_3, local_t2p_l373_fd1ef3ff75_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_async_1_7dd25c590e = True
    with state._heap.frame(state, (local_t2p_l369_94f30f14f9_0, local_t2p_l370_2b87c65c33_1, local_t2p_l371_6ecd3c440e_2, local_t2p_l372_e9c71ca793_3, local_t2p_l373_fd1ef3ff75_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l373_fd1ef3ff75_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_7, value_9)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c(state, local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3, local_t2p_l400_502dc902b0_4, local_t2p_l401_708029a851_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c = True
    with state._heap.frame(state, (local_t2p_l396_9ca710b6bd_0, local_t2p_l397_42544d1d8d_1, local_t2p_l398_6356d2a8f4_2, local_t2p_l399_3667e9a70a_3, local_t2p_l400_502dc902b0_4, local_t2p_l401_708029a851_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l397_42544d1d8d_1.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l402_f15f260e94_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l402_f15f260e94_9)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = "release"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        local_t2p_l403_6b35d8057f_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_14 = local_t2p_l401_708029a851_5.get()
                            local_t2p_l404_5f22ac6c13_14 = value_14
                            _roots.scopes[-1].append(local_t2p_l404_5f22ac6c13_14)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l402_f15f260e94_9
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l403_6b35d8057f_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l404_5f22ac6c13_14
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(True)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_17, value_19, value_21, value_22)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_24 = local_t2p_l404_5f22ac6c13_14
                        value_25 = value_24
                    value_26 = _roots.keep(value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l397_42544d1d8d_1.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("dependents")
                _stmt_stack[-1].append(value_31)
                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("size")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                value_38 = not (value_37)
                value_39 = value_38
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                if value_42:
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l401_708029a851_5.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        with _roots.heap.scope_context:
                            try:
                                value_47 = _Vector([], 0)
                                local_t2p_l405_1e5446f27f_47 = _roots.bind(_Cell(value_47))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_49 = _roots.keep(local_t2p_l405_1e5446f27f_47)
                            value_50 = value_49
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("resolve")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(True)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_44, value_46, value_51, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4, local_t2p_l411_d1da75cbbd_5):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_14_1f413d520d = True
    with state._heap.frame(state, (local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1, local_t2p_l408_0278637f05_2, local_t2p_l409_9f61996219_3, local_t2p_l410_988862de5b_4, local_t2p_l411_d1da75cbbd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l406_d8306e591d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l407_abe4c55afc_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l411_d1da75cbbd_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l408_0278637f05_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l409_9f61996219_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l411_d1da75cbbd_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_vendor_cordis_src_reflect_ts_t2p_fn_1496_01682f1b5c(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c(state, local_t2p_l539_8d81df9e6d_0, local_t2p_l540_bee0969299_1, local_t2p_l541_21c83f85b0_2, local_t2p_l542_38d677de85_3, local_t2p_l543_2f6cc98940_4, local_t2p_l544_4bfd037262_5, local_t2p_l545_923cc8f8e1_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c, unit_22cf4059b657, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_d as unit_22cf4059b657
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_16_7c9c7c0e8c = True
    with state._heap.frame(state, (local_t2p_l539_8d81df9e6d_0, local_t2p_l540_bee0969299_1, local_t2p_l541_21c83f85b0_2, local_t2p_l542_38d677de85_3, local_t2p_l543_2f6cc98940_4, local_t2p_l544_4bfd037262_5, local_t2p_l545_923cc8f8e1_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l539_8d81df9e6d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l540_bee0969299_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l541_21c83f85b0_2.get()
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l545_923cc8f8e1_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l542_38d677de85_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l543_2f6cc98940_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l545_923cc8f8e1_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_22cf4059b657.fn_vendor_cordis_src_reflect_ts_t2p_fn_1617_fcf886e37e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8(state, local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, local_t2p_l750_a99328a5cb_4, local_t2p_l751_0ff01b33b6_5, local_t2p_l752_f592c34038_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8, unit_7e146a847f0c, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_call_18_f82a2742d8 = True
    with state._heap.frame(state, (local_t2p_l746_59fb67cb5d_0, local_t2p_l747_6887dac200_1, local_t2p_l748_c69dc87999_2, local_t2p_l749_43b5bcfde9_3, local_t2p_l750_a99328a5cb_4, local_t2p_l751_0ff01b33b6_5, local_t2p_l752_f592c34038_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l746_59fb67cb5d_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l747_6887dac200_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l748_c69dc87999_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l752_f592c34038_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l749_43b5bcfde9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l750_a99328a5cb_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l751_0ff01b33b6_5.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l752_f592c34038_6.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(0.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l752_f592c34038_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(1.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_fn_1822_fc7ba5c59b(state, value_9, value_11, value_13, value_15, value_17, value_19, value_21, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438(state, local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, local_t2p_l797_4bfa0013d6_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438, unit_7e146a847f0c, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_7 as unit_7e146a847f0c
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_66336ba438 = True
    with state._heap.frame(state, (local_t2p_l793_344a959441_0, local_t2p_l794_27b0d47a26_1, local_t2p_l795_04ea3e215e_2, local_t2p_l796_5bc983b448_3, local_t2p_l797_4bfa0013d6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l797_4bfa0013d6_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("value_18157")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l797_4bfa0013d6_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l797_4bfa0013d6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l793_344a959441_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l794_27b0d47a26_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l795_04ea3e215e_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l796_5bc983b448_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f, invoke, clone, state._function_code(unit_7e146a847f0c.fn_vendor_cordis_src_reflect_ts_t2p_generat_1c0ff9198f), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9(state, local_t2p_l803_d977491218_0, local_t2p_l804_35ac0914a3_1, local_t2p_l805_7b21692dbc_2, local_t2p_l806_16615175a1_3, local_t2p_l807_11a7516021_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9, unit_621a3ceec29a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9:
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_0 as unit_621a3ceec29a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_8de2148aa9 = True
    with state._heap.frame(state, (local_t2p_l803_d977491218_0, local_t2p_l804_35ac0914a3_1, local_t2p_l805_7b21692dbc_2, local_t2p_l806_16615175a1_3, local_t2p_l807_11a7516021_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l807_11a7516021_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("key_18152")
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l807_11a7516021_4.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_7, value_8, value_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l807_11a7516021_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l803_d977491218_0.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l804_35ac0914a3_1.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l805_7b21692dbc_2.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l806_16615175a1_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_25 = capture0.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        return value_24(value_27, value_30, value_32, value_34)
                    return _Function(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0, invoke, clone, state._function_code(unit_621a3ceec29a.fn_vendor_cordis_src_reflect_ts_t2p_generat_6384e79ae0), (state, capture0, capture1, capture2, capture3,))
                value_35 = _roots.keep(value_24(value_17, value_19, value_21, value_23))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_15, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8 = False
def fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8(state, local_t2p_l848_a567c30fd7_0, local_t2p_l849_f06c4e3c00_1, local_t2p_l850_0b696ecda2_2, local_t2p_l851_e0ba5d4a20_3, local_t2p_l852_424eb2d74c_4) -> None:
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8, unit_a28d0c353178, unit_abed5a0c2429
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.reflect_63f86ea8d6.functions import part_5 as unit_abed5a0c2429
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_generat_da354e29c8 = True
    with state._heap.frame(state, (local_t2p_l848_a567c30fd7_0, local_t2p_l849_f06c4e3c00_1, local_t2p_l850_0b696ecda2_2, local_t2p_l851_e0ba5d4a20_3, local_t2p_l852_424eb2d74c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l852_424eb2d74c_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("key_18152")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("key")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_7, value_8, value_9, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l852_424eb2d74c_4.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("value_18157")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("value")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_13, value_14, value_15, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l852_424eb2d74c_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l848_a567c30fd7_0.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l849_f06c4e3c00_1.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l850_0b696ecda2_2.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l851_e0ba5d4a20_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                def value_28(capture0, capture1, capture2, capture3):
                    def invoke(argument4):
                        return unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b(state, capture0, capture1, capture2, capture3, _Cell(argument4))
                    def clone():
                        value_29 = capture0.get()
                        value_30 = _storage._copy_e18b50ad06c684(value_29, True)
                        value_31 = _Cell(value_30)
                        value_32 = capture1.get()
                        value_33 = _storage._copy_e18b50ad06c684(value_32, True)
                        value_34 = _Cell(value_33)
                        value_35 = capture2.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture3.get()
                        value_38 = _Cell(value_37)
                        return value_28(value_31, value_34, value_36, value_38)
                    return _Function(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b, invoke, clone, state._function_code(unit_abed5a0c2429.fn_vendor_cordis_src_reflect_ts_t2p_generat_30af10107b), (state, capture0, capture1, capture2, capture3,))
                value_39 = _roots.keep(value_28(value_21, value_23, value_25, value_27))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_40)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc = False
def fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc(state, local_t2p_l858_b94bc366e1_0, local_t2p_l859_766004e18a_1, local_t2p_l860_be2c5d7a16_2, local_t2p_l861_4b34706d3a_3, local_t2p_l862_a313879781_4, local_t2p_l863_185c50f04b_5, local_t2p_l864_9b48ecaf9c_6):
    "Generated function: fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc"
    global _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_reflect_ts_t2p_fn_1802_929d68fccc = True
    with state._heap.frame(state, (local_t2p_l858_b94bc366e1_0, local_t2p_l859_766004e18a_1, local_t2p_l860_be2c5d7a16_2, local_t2p_l861_4b34706d3a_3, local_t2p_l862_a313879781_4, local_t2p_l863_185c50f04b_5, local_t2p_l864_9b48ecaf9c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l863_185c50f04b_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l859_766004e18a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_13)
                return value_13
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
