# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4 = False
def fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4(state, local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4"
    global _linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f12dc68dab1e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_7 as unit_f12dc68dab1e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_fiber_ts_defineError_5_50535809d4 = True
    with state._heap.frame(state, (local_t2p_l69_b7c6e616fa_0, local_t2p_l70_df915044d4_1, local_t2p_l71_410ee583b3_2, local_t2p_l72_8a8b358134_3, local_t2p_l73_0c46b7f83c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("key")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l74_dfd2936577_8 = value_8
                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l74_dfd2936577_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = _Cell("Symbol")
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l75_8904cfc5f1_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l75_8904cfc5f1_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "for"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l76_7abea40ec6_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l75_8904cfc5f1_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l76_7abea40ec6_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l77_93acd82ba8_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l77_93acd82ba8_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l75_8904cfc5f1_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l76_7abea40ec6_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = local_t2p_l73_0c46b7f83c_4.get()
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l78_74f2c69a00_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l78_74f2c69a00_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = _Cell("Object")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(True)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l79_e582939d8a_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l79_e582939d8a_48
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = "defineProperties"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l80_57d75c6e32_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l79_e582939d8a_48
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l80_57d75c6e32_55
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l81_ac80d6242e_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l81_ac80d6242e_61
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l79_e582939d8a_48
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l80_57d75c6e32_55
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l72_8a8b358134_3.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_71)
                                    local_t2p_l82_620cd159b2_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l82_620cd159b2_71)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_73 = local_t2p_l82_620cd159b2_71
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell("name")
                                    _stmt_stack[-1].append(value_75)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_76 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_76)
                                            local_t2p_l83_8862fa430a_76 = value_76
                                            _roots.scopes[-1].append(local_t2p_l83_8862fa430a_76)
                                        with _roots.heap.statement_context:
                                            value_78 = local_t2p_l83_8862fa430a_76
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell("value")
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = local_t2p_l73_0c46b7f83c_4.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_79, value_80, value_82)
                                        with _roots.heap.statement_context:
                                            value_84 = local_t2p_l83_8862fa430a_76
                                            value_85 = _Cell(value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell("writable")
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = True
                                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_85, value_86, value_89)
                                        with _roots.heap.statement_context:
                                            value_91 = local_t2p_l83_8862fa430a_76
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("configurable")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = True
                                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_94,))
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = _Cell(value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_92, value_93, value_96)
                                        value_98 = local_t2p_l83_8862fa430a_76
                                        value_99 = value_98
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_100)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l82_620cd159b2_71
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l74_dfd2936577_8
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _Cell(value_108)
                                    _stmt_stack[-1].append(value_109)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_110 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_110)
                                            local_t2p_l84_b80febd6a6_110 = value_110
                                            _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_110)
                                        with _roots.heap.statement_context:
                                            value_112 = local_t2p_l84_b80febd6a6_110
                                            value_113 = _Cell(value_112)
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell("value")
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = True
                                            value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_113, value_114, value_117)
                                        value_119 = local_t2p_l84_b80febd6a6_110
                                        value_120 = value_119
                                    value_121 = _Cell(value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_103, value_109, value_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_123 = local_t2p_l82_620cd159b2_71
                                value_124 = value_123
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = _roots.keep(_Vector([value_70, value_125], 2))
                            local_t2p_l85_d19e62c43f_126 = _roots.bind(_Cell(value_126))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_128 = _roots.keep(local_t2p_l85_d19e62c43f_126)
                        value_129 = value_128
                    value_130 = _Cell(value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_130)
                    _stmt_stack[-1].append(value_131)
                    value_132 = value_131
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_133 = _Cell("")
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell(1.0)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(False)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(True)
                _stmt_stack[-1].append(value_137)
                value_138 = local_t2p_l74_dfd2936577_8
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                def value_140(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_141 = capture0.get()
                        value_142 = _Cell(value_141)
                        return value_140(value_142)
                    return _Function(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75, invoke, clone, state._function_code(unit_f12dc68dab1e.fn_vendor_cordis_src_fiber_ts_t2p_call_6198_70ef113c75), (state, capture0,))
                value_143 = _roots.keep(value_140(value_139))
                value_144 = _Cell(value_143)
                _stmt_stack[-1].append(value_144)
                value_145 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_133, value_134, value_135, value_136, value_137, value_144)
                _stmt_stack[-1].append(value_145)
                _roots.operands[0].append(value_145)
                return value_145
            except (_Return, _Thrown) as _stmt_error:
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
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_146)
                return value_146
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c = False
def fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c, unit_5b13a77dc822
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_module_re_f34078cf8c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8 = False
def fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8(state, local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, local_t2p_l199_7c77063e68_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8, unit_7d0fb497d195, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_c as unit_7d0fb497d195
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_construct_0efc42cbc8 = True
    with state._heap.frame(state, (local_t2p_l195_c327a541d6_0, local_t2p_l196_c7afb23433_1, local_t2p_l197_205f8a75d2_2, local_t2p_l198_da5bf2b888_3, local_t2p_l199_7c77063e68_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l195_c327a541d6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l197_205f8a75d2_2.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l196_c7afb23433_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l198_da5bf2b888_3.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(0.0)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l199_7c77063e68_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_7d0fb497d195.fn_vendor_cordis_src_fiber_ts_t2p_ctor_767__ad70c567d0(state, value_7, value_9, value_11, value_16, value_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_20)
                return value_20
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0(state, local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3, local_t2p_l395_a63f6b0a08_4, local_t2p_l396_9ca710b6bd_5, local_t2p_l397_42544d1d8d_6) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_158_a026b71ad0 = True
    with state._heap.frame(state, (local_t2p_l391_0a6d4143c5_0, local_t2p_l392_0156687b58_1, local_t2p_l393_684f42a4bb_2, local_t2p_l394_ee865972b1_3, local_t2p_l395_a63f6b0a08_4, local_t2p_l396_9ca710b6bd_5, local_t2p_l397_42544d1d8d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l397_42544d1d8d_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d(state, local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d, unit_a28d0c353178, unit_ab73eb7c742f
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_0 as unit_ab73eb7c742f
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_189_40cb3d867d = True
    with state._heap.frame(state, (local_t2p_l750_a99328a5cb_0, local_t2p_l751_0ff01b33b6_1, local_t2p_l752_f592c34038_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l752_f592c34038_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("reason_18965")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l752_f592c34038_2.get()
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
                value_12 = local_t2p_l752_f592c34038_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l750_a99328a5cb_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l751_0ff01b33b6_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _Cell(value_19)
                        value_21 = capture1.get()
                        value_22 = _Cell(value_21)
                        return value_18(value_20, value_22)
                    return _Function(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860, invoke, clone, state._function_code(unit_ab73eb7c742f.fn_vendor_cordis_src_fiber_ts_t2p_async_189_510913f860), (state, capture0, capture1,))
                value_23 = _roots.keep(value_18(value_15, value_17))
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_24)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe(state, local_t2p_l890_81eec5714b_0, local_t2p_l891_d1382abcb2_1, local_t2p_l892_9fa616feda_2, local_t2p_l893_e4f1de5e53_3, local_t2p_l894_2801a66eb1_4, local_t2p_l895_a5e669fba9_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe, unit_46d50e75275d
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_e as unit_46d50e75275d
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2018_b35a28abbe = True
    with state._heap.frame(state, (local_t2p_l890_81eec5714b_0, local_t2p_l891_d1382abcb2_1, local_t2p_l892_9fa616feda_2, local_t2p_l893_e4f1de5e53_3, local_t2p_l894_2801a66eb1_4, local_t2p_l895_a5e669fba9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l890_81eec5714b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l891_d1382abcb2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l895_a5e669fba9_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l892_9fa616feda_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l893_e4f1de5e53_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_46d50e75275d.fn_vendor_cordis_src_fiber_ts_t2p_fn_20188__f1245bb3c8(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d(state, local_t2p_l1116_2736728410_0, local_t2p_l1117_af23be2dfd_1, local_t2p_l1118_aebb9bd0d5_2, local_t2p_l1119_a7f4635d43_3, local_t2p_l1120_c39107b961_4):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d, unit_5b13a77dc822, unit_5f1acd6a945c, unit_ac73ed8aef22
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_21873__f1600d7e3d = True
    with state._heap.frame(state, (local_t2p_l1116_2736728410_0, local_t2p_l1117_af23be2dfd_1, local_t2p_l1118_aebb9bd0d5_2, local_t2p_l1119_a7f4635d43_3, local_t2p_l1120_c39107b961_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1120_c39107b961_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("symbols")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("symbols")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("effect")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_7, value_16)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec = False
def fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec(state, local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_method_24_84324164ec = True
    with state._heap.frame(state, (local_t2p_l1288_bb17b16ab2_0, local_t2p_l1289_4acf7b4858_1, local_t2p_l1290_1f4f246d68_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = local_t2p_l1289_4acf7b4858_1.get()
                        _stmt_stack[-1].append(value_4)
                        value_5 = _Cell(value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell("ctx")
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("fiber")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l1291_6c83bfb5c3_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1291_6c83bfb5c3_10)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_12 = "config"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        local_t2p_l1292_b7f473c893_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l1292_b7f473c893_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_15 = local_t2p_l1290_1f4f246d68_2.get()
                            local_t2p_l1293_d1227a5353_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l1293_d1227a5353_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l1291_6c83bfb5c3_10
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l1292_b7f473c893_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l1293_d1227a5353_15
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(True)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_18, value_20, value_22, value_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_25 = local_t2p_l1293_d1227a5353_15
                        value_26 = value_25
                    value_27 = _roots.keep(value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_28 = local_t2p_l1289_4acf7b4858_1.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("ctx")
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("fiber")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l1294_54ab7f0ac5_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1294_54ab7f0ac5_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_36 = "_configRevision"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        local_t2p_l1295_bfe53dcffb_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l1295_bfe53dcffb_37)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_39 = local_t2p_l1294_54ab7f0ac5_34
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1295_bfe53dcffb_37
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_40, value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l1296_9c730cf0af_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l1296_9c730cf0af_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l1296_9c730cf0af_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(1.0)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        local_t2p_l1297_92a6578337_50 = value_50
                        _roots.scopes[-1].append(local_t2p_l1297_92a6578337_50)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_52 = local_t2p_l1294_54ab7f0ac5_34
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = local_t2p_l1295_bfe53dcffb_37
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l1297_92a6578337_50
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(True)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_53, value_55, value_57, value_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l1296_9c730cf0af_45
                    value_61 = value_60
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40(state, local_t2p_l1529_2cdfe32e2a_0, local_t2p_l1530_bff00b1b89_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40, unit_3d0c4d3b503e, unit_4d00454b338b, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40 = True
    with state._heap.frame(state, (local_t2p_l1529_2cdfe32e2a_0, local_t2p_l1530_bff00b1b89_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1530_bff00b1b89_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l1531_b5bcb4915c_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1531_b5bcb4915c_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1531_b5bcb4915c_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "values"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l1532_3de3f6f628_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l1532_3de3f6f628_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l1531_b5bcb4915c_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1532_3de3f6f628_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l1533_4e7cc570f9_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l1533_4e7cc570f9_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l1533_4e7cc570f9_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l1531_b5bcb4915c_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1532_3de3f6f628_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = local_t2p_l1530_bff00b1b89_1.get()
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("committed")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    local_t2p_l1534_2f0126af09_33 = value_33
                                    _roots.scopes[-1].append(local_t2p_l1534_2f0126af09_33)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_35 = local_t2p_l1534_2f0126af09_33
                                value_36 = value_35.tag
                                value_37 = value_36 == 0
                                value_38 = value_37
                                if not value_37:
                                    value_39 = local_t2p_l1534_2f0126af09_33
                                    value_40 = value_39.tag
                                    value_41 = value_40 == 1
                                    value_38 = value_41
                                if value_38:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_43 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_43)
                                            local_t2p_l1535_5856fc5108_43 = value_43
                                            _roots.scopes[-1].append(local_t2p_l1535_5856fc5108_43)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_45 = local_t2p_l1535_5856fc5108_43
                                        value_46 = value_45
                                    value_42 = value_46
                                else:
                                    value_47 = local_t2p_l1534_2f0126af09_33
                                    value_42 = value_47
                                value_48 = _roots.keep(value_42)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l1536_d8bb7059b9_50 = _roots.bind(_Cell(value_50))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l1536_d8bb7059b9_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l1530_bff00b1b89_1.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l1529_2cdfe32e2a_0.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                def value_63(capture0):
                    def invoke(argument1):
                        return unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee(state, capture0, _Cell(argument1))
                    def clone():
                        value_64 = capture0.get()
                        value_65 = _Cell(value_64)
                        return value_63(value_65)
                    return _Function(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee, invoke, clone, state._function_code(unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_t2p_async_265_2eedc0d6ee), (state, capture0,))
                value_66 = _roots.keep(value_63(value_62))
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_60, value_67)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a(state, local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a = True
    with state._heap.frame(state, (local_t2p_l1537_806582c30e_0, local_t2p_l1538_ad9b9c5e2f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1538_ad9b9c5e2f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("impl_27854")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("impl")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_4, value_5, value_6, value_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1538_ad9b9c5e2f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1537_806582c30e_0.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                def value_13(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40(state, capture0, _Cell(argument1))
                    def clone():
                        value_14 = capture0.get()
                        value_15 = _Cell(value_14)
                        return value_13(value_15)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_2d906c9f40), (state, capture0,))
                value_16 = _roots.keep(value_13(value_12))
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_10, value_17)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9(state, local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9, unit_a28d0c353178
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_8a5a711cf9 = True
    with state._heap.frame(state, (local_t2p_l1539_13f4ece946_0, local_t2p_l1540_6320537a83_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1540_6320537a83_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1540_6320537a83_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1539_13f4ece946_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                def value_11(capture0):
                    def invoke(argument1):
                        return fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a(state, capture0, _Cell(argument1))
                    def clone():
                        value_12 = capture0.get()
                        value_13 = _Cell(value_12)
                        return value_11(value_13)
                    return _Function(fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_async_265_6021d7f50a), (state, capture0,))
                value_14 = _roots.keep(value_11(value_10))
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_4, value_8, value_15)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a(state, local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1, local_t2p_l1543_5841177602_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_1ce76f843a = True
    with state._heap.frame(state, (local_t2p_l1541_ba1e5be0e1_0, local_t2p_l1542_f50184dca6_1, local_t2p_l1543_5841177602_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1543_5841177602_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_5, value_7)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e(state, local_t2p_l1621_5eca5aa561_0, local_t2p_l1622_fa4d1e5576_1, local_t2p_l1623_8aa01d5e3c_2) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e, unit_a28d0c353178, unit_ce1b27041777
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_1 as unit_ce1b27041777
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_274_0b2aa7872e = True
    with state._heap.frame(state, (local_t2p_l1621_5eca5aa561_0, local_t2p_l1622_fa4d1e5576_1, local_t2p_l1623_8aa01d5e3c_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l1623_8aa01d5e3c_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("dispose_27480")
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1623_8aa01d5e3c_2.get()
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
                value_12 = local_t2p_l1623_8aa01d5e3c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1621_5eca5aa561_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1622_fa4d1e5576_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _Cell(value_22)
                        return value_18(value_21, value_23)
                    return _Function(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3, invoke, clone, state._function_code(unit_ce1b27041777.fn_vendor_cordis_src_fiber_ts_t2p_async_274_3b9dac6fe3), (state, capture0, capture1,))
                value_24 = _roots.keep(value_18(value_15, value_17))
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_25)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714 = False
def fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714(state, local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1, local_t2p_l1685_791d5f4095_2, local_t2p_l1686_fc54688f4c_3, local_t2p_l1687_333aa36c35_4, local_t2p_l1688_0a5879c86c_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714, unit_7b3fe7ddb961, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714 = True
    with state._heap.frame(state, (local_t2p_l1683_417405a233_0, local_t2p_l1684_164d789558_1, local_t2p_l1685_791d5f4095_2, local_t2p_l1686_fc54688f4c_3, local_t2p_l1687_333aa36c35_4, local_t2p_l1688_0a5879c86c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l1684_164d789558_1.get()
                        local_t2p_l1689_c3f853fbdd_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1689_c3f853fbdd_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_9 = "_release"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        local_t2p_l1690_235914cbbd_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l1690_235914cbbd_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_12 = local_t2p_l1688_0a5879c86c_5.get()
                            local_t2p_l1691_5103abea50_12 = value_12
                            _roots.scopes[-1].append(local_t2p_l1691_5103abea50_12)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_14 = local_t2p_l1689_c3f853fbdd_7
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1690_235914cbbd_10
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1691_5103abea50_12
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = _Cell(True)
                            _stmt_stack[-1].append(value_20)
                            value_21 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_15, value_17, value_19, value_20)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_22 = local_t2p_l1691_5103abea50_12
                        value_23 = value_22
                    value_24 = _roots.keep(value_23)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d(state, local_t2p_l1692_eda90cdc6e_0, local_t2p_l1693_155f42afa1_1, local_t2p_l1694_652d4f0a7a_2, local_t2p_l1695_0aae7a2891_3, local_t2p_l1696_7c082f9cd6_4, local_t2p_l1697_c311290fba_5):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d = True
    with state._heap.frame(state, (local_t2p_l1692_eda90cdc6e_0, local_t2p_l1693_155f42afa1_1, local_t2p_l1694_652d4f0a7a_2, local_t2p_l1695_0aae7a2891_3, local_t2p_l1696_7c082f9cd6_4, local_t2p_l1697_c311290fba_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1692_eda90cdc6e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1693_155f42afa1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1697_c311290fba_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1694_652d4f0a7a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1695_0aae7a2891_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1697_c311290fba_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = fn_vendor_cordis_src_fiber_ts_t2p_fn_27126__8737991714(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386 = False
def fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386(state, local_t2p_l1698_874b103f2b_0, local_t2p_l1699_9ba02651eb_1) -> None:
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386, unit_4d89f1d7a209, unit_9cf40e83cb9a, unit_a28d0c353178, unit_dcd72f028c34, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_9 as unit_dcd72f028c34
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_async_265_6373570386 = True
    with state._heap.frame(state, (local_t2p_l1698_874b103f2b_0, local_t2p_l1699_9ba02651eb_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l1699_9ba02651eb_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("Promise")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("")
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(1.0)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(False)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(True)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1698_874b103f2b_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1699_9ba02651eb_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        def value_20(capture0, capture1):
                            def invoke(argument2, argument3, argument4, argument5):
                                return fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                            def clone():
                                value_21 = capture0.get()
                                value_22 = _Cell(value_21)
                                value_23 = capture1.get()
                                value_24 = _storage._copy_e18b50ad06c684(value_23, True)
                                value_25 = _Cell(value_24)
                                return value_20(value_22, value_25)
                            return _Function(fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d, invoke, clone, state._function_code(fn_vendor_cordis_src_fiber_ts_t2p_call_2712_cfc412c66d), (state, capture0, capture1,))
                        value_26 = _roots.keep(value_20(value_15, value_19))
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_9, value_10, value_11, value_12, value_13, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_29], 1))
                        local_t2p_l1700_2c73da1af7_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l1700_2c73da1af7_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_8, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l1699_9ba02651eb_1.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l1698_874b103f2b_0.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                def value_42(capture0):
                    def invoke(argument1):
                        return unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c(state, capture0, _Cell(argument1))
                    def clone():
                        value_43 = capture0.get()
                        value_44 = _Cell(value_43)
                        return value_42(value_44)
                    return _Function(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c, invoke, clone, state._function_code(unit_dcd72f028c34.fn_vendor_cordis_src_fiber_ts_t2p_async_265_be5cc98f7c), (state, capture0,))
                value_45 = _roots.keep(value_42(value_41))
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_39, value_46)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495 = False
def fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495(state, local_t2p_l2250_bc78649bad_0, local_t2p_l2251_949fac3eb5_1, local_t2p_l2252_a76c7c5586_2, local_t2p_l2253_3096a5c0b8_3):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495, unit_4d00454b338b, unit_c5fed1039dd5
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495:
        from harness._translated.units.vendor.cordis.src.fiber_fb95c41cd4.functions import part_5 as unit_4d00454b338b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_call_vend_7b19093495 = True
    with state._heap.frame(state, (local_t2p_l2250_bc78649bad_0, local_t2p_l2251_949fac3eb5_1, local_t2p_l2252_a76c7c5586_2, local_t2p_l2253_3096a5c0b8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2251_949fac3eb5_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2253_3096a5c0b8_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2250_bc78649bad_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2253_3096a5c0b8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2253_3096a5c0b8_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4d00454b338b.fn_vendor_cordis_src_fiber_ts_resolveConfig_2fd7f6c9e7(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77 = False
def fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77(state):
    "Generated function: fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77"
    global _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77, unit_adc6ddd27694
    if not _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77:
        from harness._translated.units.vendor.cordis.src import fiber_fb95c41cd4 as unit_adc6ddd27694
        _linked_fn_vendor_cordis_src_fiber_ts_t2p_export_ve_593a99da77 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_vendor_cordis_src_fiber_ts_FiberError_63_2b874eed5f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
