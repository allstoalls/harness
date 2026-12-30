# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_c8d405882a = False
def fn____npm_cache_packages_087394cbb9aede56c3_c8d405882a(state, local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5, local_t2p_l175_9a4619eb6b_6, local_t2p_l176_e12fe5541c_7, local_t2p_l177_6943ff4e80_8, local_t2p_l178_3fae759af4_9, local_t2p_l179_3f91bb9e57_10, local_t2p_l180_1b5db7117d_11, local_t2p_l181_d33c509333_12, local_t2p_l182_cadb927072_13):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_c8d405882a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_c8d405882a, unit_232313f05355, unit_3d0c4d3b503e, unit_51fda80c043a, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_c8d405882a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_c8d405882a = True
    with state._heap.frame(state, (local_t2p_l169_cfb1510321_0, local_t2p_l170_ee05324780_1, local_t2p_l171_a234491217_2, local_t2p_l172_329f1406cf_3, local_t2p_l173_06567c6827_4, local_t2p_l174_40543aba3e_5, local_t2p_l175_9a4619eb6b_6, local_t2p_l176_e12fe5541c_7, local_t2p_l177_6943ff4e80_8, local_t2p_l178_3fae759af4_9, local_t2p_l179_3f91bb9e57_10, local_t2p_l180_1b5db7117d_11, local_t2p_l181_d33c509333_12, local_t2p_l182_cadb927072_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = _Cell("r")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l183_c8ce4b4dfb_17 = value_17
                _roots.scopes[-1].append(local_t2p_l183_c8ce4b4dfb_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("action")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l184_b59a86a168_21 = value_21
                _roots.scopes[-1].append(local_t2p_l184_b59a86a168_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l183_c8ce4b4dfb_17
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l169_cfb1510321_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                with _roots.heap.scope_context:
                    try:
                        value_29 = local_t2p_l180_1b5db7117d_11.get()
                        value_30 = _Cell(value_29)
                        value_31 = local_t2p_l181_d33c509333_12.get()
                        value_32 = _Cell(value_31)
                        value_33 = _Vector([value_30, value_32], 2)
                        local_t2p_l185_cf50a3ed13_33 = _roots.bind(_Cell(value_33))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = _roots.keep(local_t2p_l185_cf50a3ed13_33)
                    value_36 = value_35
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell("set")
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(True)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_26, value_28, value_37, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_41)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l176_e12fe5541c_7.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                value_48 = not (value_47)
                value_49 = value_48
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_49,))
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_51)
                if value_52:
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l183_c8ce4b4dfb_17
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_54)
                        _stmt_stack[-1].append(value_55)
                        _roots.operands[0].append(value_55)
                        return value_55
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l184_b59a86a168_21
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l182_cadb927072_13.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    try:
                        value_60 = 0.0
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_60,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_59, value_64)
                value_66 = value_65
                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_66,))
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                if value_69:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_71 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                            _stmt_stack[-1].append(value_71)
                            local_t2p_l186_9ff616a9ae_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_71)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_73 = local_t2p_l186_9ff616a9ae_71
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell("type")
                            _stmt_stack[-1].append(value_75)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l172_329f1406cf_3.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    local_t2p_l187_a8ac76b31e_78 = value_78
                                    _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_78)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_80 = local_t2p_l187_a8ac76b31e_78
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                                if value_82:
                                    value_84 = local_t2p_l187_a8ac76b31e_78
                                    value_83 = value_84
                                else:
                                    value_85 = "anonymous"
                                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                    _stmt_stack[-1].append(value_86)
                                    value_83 = value_86
                                value_87 = _roots.keep(value_83)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_74, value_75, value_88)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_90 = local_t2p_l186_9ff616a9ae_71
                        value_91 = value_90
                    value_70 = value_91
                else:
                    value_92 = local_t2p_l182_cadb927072_13.get()
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_93)
                    value_95 = value_94
                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_95,))
                    _stmt_stack[-1].append(value_96)
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = "string"
                    value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                    _stmt_stack[-1].append(value_99)
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    value_101 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_97, value_100)
                    value_102 = value_101
                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                    _stmt_stack[-1].append(value_103)
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_104)
                    if value_105:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_107 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_107)
                                local_t2p_l188_42f5e9db0d_107 = value_107
                                _roots.scopes[-1].append(local_t2p_l188_42f5e9db0d_107)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l188_42f5e9db0d_107
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = _Cell("type")
                                _stmt_stack[-1].append(value_111)
                                value_112 = local_t2p_l182_cadb927072_13.get()
                                _stmt_stack[-1].append(value_112)
                                value_113 = _Cell(value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_110, value_111, value_113)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_115 = local_t2p_l188_42f5e9db0d_107
                            value_116 = value_115
                        value_106 = value_116
                    else:
                        value_117 = local_t2p_l182_cadb927072_13.get()
                        _stmt_stack[-1].append(value_117)
                        value_106 = value_117
                    value_70 = value_106
                value_118 = _Cell(value_70)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_118)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_120 = local_t2p_l173_06567c6827_4.get()
                _stmt_stack[-1].append(value_120)
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                with _roots.heap.scope_context:
                    try:
                        value_124 = 0.0
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_126)
                    value_127 = value_126
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_123, value_128)
                value_130 = value_129
                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                if value_133:
                    _stmt_stack.append([])
                    try:
                        value_134 = local_t2p_l175_9a4619eb6b_6.get()
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_138)
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_137, value_139)
                        value_141 = value_140
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_141,))
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_143)
                        if value_144:
                            with _roots.heap.scope_context:
                                try:
                                    value_146 = 0.0
                                    value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_148)
                                value_149 = value_148
                            value_145 = value_149
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_150 = local_t2p_l175_9a4619eb6b_6.get()
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_151)
                                    _stmt_stack[-1].append(value_152)
                                    local_t2p_l189_8a5c294126_152 = value_152
                                    _roots.scopes[-1].append(local_t2p_l189_8a5c294126_152)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_154 = local_t2p_l189_8a5c294126_152
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = "send"
                                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = _Cell(value_157)
                                    _stmt_stack[-1].append(value_158)
                                    value_159 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_155, value_158)
                                    _stmt_stack[-1].append(value_159)
                                    local_t2p_l190_f685e4f0ec_159 = value_159
                                    _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_159)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_161 = local_t2p_l189_8a5c294126_152
                                    value_162 = _Cell(value_161)
                                    _stmt_stack[-1].append(value_162)
                                    value_163 = local_t2p_l190_f685e4f0ec_159
                                    value_164 = _Cell(value_163)
                                    _stmt_stack[-1].append(value_164)
                                    value_165 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_162, value_164)
                                    _stmt_stack[-1].append(value_165)
                                    local_t2p_l191_cb775d94fb_165 = value_165
                                    _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_165)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_167 = local_t2p_l191_cb775d94fb_165
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = local_t2p_l189_8a5c294126_152
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = local_t2p_l190_f685e4f0ec_159
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_173 = local_t2p_l184_b59a86a168_21
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = _Cell(value_175)
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = local_t2p_l170_ee05324780_1.get()
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        def value_181():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_182 = _Vector([], 0)
                                                    local_t2p_l192_b4c235048b_182 = _roots.bind(_Cell(value_182))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_184 = _roots.keep(local_t2p_l192_b4c235048b_182)
                                                value_185 = value_184
                                            return value_185
                                        value_186 = _roots.keep(value_181())
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = _Cell("get")
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell(True)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_178, value_180, value_187, value_188, value_189)
                                        _stmt_stack[-1].append(value_190)
                                        value_191 = _Cell(value_190)
                                        _stmt_stack[-1].append(value_191)
                                        value_192 = _roots.keep(_Vector([value_176, value_191], 2))
                                        local_t2p_l193_447a231ebb_192 = _roots.bind(_Cell(value_192))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_194 = _roots.keep(local_t2p_l193_447a231ebb_192)
                                    value_195 = value_194
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_168, value_170, value_172, value_196)
                                _stmt_stack[-1].append(value_197)
                                value_198 = value_197
                            value_145 = value_198
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_199 = local_t2p_l183_c8ce4b4dfb_17
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                        _stmt_stack[-1].append(value_201)
                        _roots.operands[0].append(value_201)
                        return value_201
                    except (_Return, _Thrown) as _stmt_error:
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
                value_202 = local_t2p_l175_9a4619eb6b_6.get()
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_205, value_207)
                value_209 = value_208
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                if value_212:
                    with _roots.heap.scope_context:
                        try:
                            value_214 = 0.0
                            value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_214,))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_216)
                        value_217 = value_216
                    value_213 = value_217
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_218 = local_t2p_l175_9a4619eb6b_6.get()
                            _stmt_stack[-1].append(value_218)
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                            _stmt_stack[-1].append(value_220)
                            local_t2p_l194_cfeac37c04_220 = value_220
                            _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_220)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_222 = local_t2p_l194_cfeac37c04_220
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = "send"
                            value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                            _stmt_stack[-1].append(value_225)
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_223, value_226)
                            _stmt_stack[-1].append(value_227)
                            local_t2p_l195_c327a541d6_227 = value_227
                            _roots.scopes[-1].append(local_t2p_l195_c327a541d6_227)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_229 = local_t2p_l194_cfeac37c04_220
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l195_c327a541d6_227
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_230, value_232)
                            _stmt_stack[-1].append(value_233)
                            local_t2p_l196_c7afb23433_233 = value_233
                            _roots.scopes[-1].append(local_t2p_l196_c7afb23433_233)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_235 = local_t2p_l196_c7afb23433_233
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = local_t2p_l194_cfeac37c04_220
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = local_t2p_l195_c327a541d6_227
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_241 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_241)
                                        local_t2p_l197_205f8a75d2_241 = value_241
                                        _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_241)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_243 = local_t2p_l197_205f8a75d2_241
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = local_t2p_l184_b59a86a168_21
                                        value_246 = _Cell(value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246)
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = _Cell(value_247)
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_244, value_248)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_250 = local_t2p_l197_205f8a75d2_241
                                        value_251 = _Cell(value_250)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = _Cell("type")
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = ""
                                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_253,))
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = _Cell(value_254)
                                        _stmt_stack[-1].append(value_255)
                                        value_256 = local_t2p_l173_06567c6827_4.get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = _Cell(value_260)
                                        _stmt_stack[-1].append(value_261)
                                        value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_255, value_261)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = _Cell(value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = "/"
                                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                        _stmt_stack[-1].append(value_265)
                                        value_266 = _Cell(value_265)
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = local_t2p_l184_b59a86a168_21
                                        value_268 = _Cell(value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_268)
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _Cell(value_269)
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = _Cell("type")
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_270, value_271)
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = _Cell(value_272)
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = _Cell(value_274)
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = ""
                                        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell(value_277)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_275, value_278)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _Cell(value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_266, value_280)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = _Cell(value_281)
                                        _stmt_stack[-1].append(value_282)
                                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_263, value_282)
                                        _stmt_stack[-1].append(value_283)
                                        value_284 = _Cell(value_283)
                                        _stmt_stack[-1].append(value_284)
                                        value_285 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_251, value_252, value_284)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_286 = local_t2p_l197_205f8a75d2_241
                                    value_287 = value_286
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_289 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_289)
                                        local_t2p_l198_da5bf2b888_289 = value_289
                                        _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_289)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_291 = local_t2p_l198_da5bf2b888_289
                                        value_292 = _Cell(value_291)
                                        _stmt_stack[-1].append(value_292)
                                        value_293 = state.global____npm_cache_packages_087394cbb9aede56c3_8cddb70353.get()
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = _Cell(value_293)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = _Cell("getTrackedConnectionState")
                                        _stmt_stack[-1].append(value_295)
                                        value_296 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_294, value_295)
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = _Cell(value_296)
                                        _stmt_stack[-1].append(value_297)
                                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = _Cell(value_298)
                                        _stmt_stack[-1].append(value_299)
                                        def value_300():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_301 = local_t2p_l174_40543aba3e_5.get()
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = _Cell(value_301)
                                                    _stmt_stack[-1].append(value_302)
                                                    value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302)
                                                    _stmt_stack[-1].append(value_303)
                                                    value_304 = _Cell(value_303)
                                                    _stmt_stack[-1].append(value_304)
                                                    value_305 = _Cell("name")
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_304, value_305)
                                                    _stmt_stack[-1].append(value_306)
                                                    value_307 = _Cell(value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = _roots.keep(_Vector([value_307], 1))
                                                    local_t2p_l199_7c77063e68_308 = _roots.bind(_Cell(value_308))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_310 = _roots.keep(local_t2p_l199_7c77063e68_308)
                                                value_311 = value_310
                                            return value_311
                                        value_312 = _roots.keep(value_300())
                                        value_313 = _Cell(value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = _Cell("getTrackedConnectionState")
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = _Cell(True)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_297, value_299, value_313, value_314, value_315)
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_292, value_317)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_319 = local_t2p_l198_da5bf2b888_289
                                        value_320 = _Cell(value_319)
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = local_t2p_l173_06567c6827_4.get()
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = _Cell(value_321)
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_322)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = _Cell(value_323)
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = unit_232313f05355.fn_t2p_rt_core_ts_jsToOwnKey_125877____571d12850b(state, value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = _Cell(value_325)
                                        _stmt_stack[-1].append(value_326)
                                        def value_327():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_328 = local_t2p_l171_a234491217_2.get()
                                                    local_t2p_l200_41909c15b8_328 = value_328
                                                    _roots.scopes[-1].append(local_t2p_l200_41909c15b8_328)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_330 = local_t2p_l200_41909c15b8_328
                                                    value_331 = _Cell(value_330)
                                                    _stmt_stack[-1].append(value_331)
                                                    value_332 = "getState"
                                                    value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_332,))
                                                    _stmt_stack[-1].append(value_333)
                                                    value_334 = _Cell(value_333)
                                                    _stmt_stack[-1].append(value_334)
                                                    value_335 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_331, value_334)
                                                    _stmt_stack[-1].append(value_335)
                                                    local_t2p_l201_6cec617665_335 = value_335
                                                    _roots.scopes[-1].append(local_t2p_l201_6cec617665_335)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_337 = local_t2p_l200_41909c15b8_328
                                                    value_338 = _Cell(value_337)
                                                    _stmt_stack[-1].append(value_338)
                                                    value_339 = local_t2p_l201_6cec617665_335
                                                    value_340 = _Cell(value_339)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_338, value_340)
                                                    _stmt_stack[-1].append(value_341)
                                                    local_t2p_l202_29620d5fd4_341 = value_341
                                                    _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_341)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_343 = local_t2p_l202_29620d5fd4_341
                                                value_344 = _Cell(value_343)
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = local_t2p_l200_41909c15b8_328
                                                value_346 = _Cell(value_345)
                                                _stmt_stack[-1].append(value_346)
                                                value_347 = local_t2p_l201_6cec617665_335
                                                value_348 = _Cell(value_347)
                                                _stmt_stack[-1].append(value_348)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_349 = _Vector([], 0)
                                                        local_t2p_l203_4e0e49947a_349 = _roots.bind(_Cell(value_349))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_351 = _roots.keep(local_t2p_l203_4e0e49947a_349)
                                                    value_352 = value_351
                                                value_353 = _Cell(value_352)
                                                _stmt_stack[-1].append(value_353)
                                                value_354 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_344, value_346, value_348, value_353)
                                                _stmt_stack[-1].append(value_354)
                                                value_355 = value_354
                                            return value_355
                                        value_356 = _roots.keep(value_327())
                                        value_357 = _Cell(value_356)
                                        _stmt_stack[-1].append(value_357)
                                        value_358 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDefineKeyValue_127157___f7eafb0beb(state, value_320, value_326, value_357)
                                    value_359 = local_t2p_l198_da5bf2b888_289
                                    value_360 = value_359
                                value_361 = _Cell(value_360)
                                _stmt_stack[-1].append(value_361)
                                value_362 = _roots.keep(_Vector([value_288, value_361], 2))
                                local_t2p_l204_5d2babe075_362 = _roots.bind(_Cell(value_362))
                            value_364 = _roots.keep(local_t2p_l204_5d2babe075_362)
                            value_365 = value_364
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_236, value_238, value_240, value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = value_367
                    value_213 = value_368
            _stmt_stack.append([])
            try:
                value_369 = local_t2p_l183_c8ce4b4dfb_17
                value_370 = _Cell(value_369)
                _stmt_stack[-1].append(value_370)
                value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                _stmt_stack[-1].append(value_371)
                _roots.operands[0].append(value_371)
                return value_371
            except (_Return, _Thrown) as _stmt_error:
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
                value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_372)
                return value_372
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_8d09243ac2 = False
def fn____npm_cache_packages_087394cbb9aede56c3_8d09243ac2(state, local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, local_t2p_l235_26c22d455c_2, local_t2p_l236_fe30b3e5b5_3, local_t2p_l237_c486ecb3d7_4, local_t2p_l238_82cc8a8f4f_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_8d09243ac2"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_8d09243ac2, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_8d09243ac2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_8d09243ac2 = True
    with state._heap.frame(state, (local_t2p_l233_e0ea624ee3_0, local_t2p_l234_99f8724dff_1, local_t2p_l235_26c22d455c_2, local_t2p_l236_fe30b3e5b5_3, local_t2p_l237_c486ecb3d7_4, local_t2p_l238_82cc8a8f4f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l238_82cc8a8f4f_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l239_4a1fc9c484_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l240_b2de68daa3_10 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_12 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_14 = local_t2p_l239_4a1fc9c484_9.get()
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(value_14)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_16)
                                    value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_15, value_16)
                                    _stmt_stack[-1].append(value_17)
                                    local_t2p_l240_b2de68daa3_10.value = value_17
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_13:
                                if value_13.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l241_ea025e53d8_17 = _roots.bind(_Cell(value_13.value))
                                        with _roots.heap.statement_context:
                                            value_19 = None
                                            try:
                                                try:
                                                    def value_21():
                                                        with _roots.heap.statement_context:
                                                            value_22 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_24 = local_t2p_l239_4a1fc9c484_9.get()
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = _Cell(value_24)
                                                                        _stmt_stack[-1].append(value_25)
                                                                        value_26 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_25)
                                                                except _Thrown as value_23:
                                                                    if value_23.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l242_b6edf2537f_26 = _roots.bind(_Cell(value_23.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_23:
                                                                value_22 = value_23
                                                            if not isinstance(value_22, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_22):
                                                                        pass
                                                                except BaseException as value_23:
                                                                    value_22 = value_23
                                                            if value_22 is not None:
                                                                raise value_22
                                                    value_21()
                                                except _Thrown as value_20:
                                                    if value_20.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l243_ca8ea9adc4_27 = _roots.bind(_Cell(value_20.value))
                                                    else:
                                                        raise
                                            except BaseException as value_20:
                                                value_19 = value_20
                                            if not isinstance(value_19, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_19):
                                                        pass
                                                except BaseException as value_20:
                                                    value_19 = value_20
                                            if value_19 is not None:
                                                raise value_19
                                        _stmt_stack.append([])
                                        try:
                                            value_29 = local_t2p_l241_ea025e53d8_17.get()
                                            _stmt_stack[-1].append(value_29)
                                            raise _Thrown("_exception_e18b50ad06c684", value_29, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_13:
                            value_12 = value_13
                        if not isinstance(value_12, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_12):
                                    pass
                            except BaseException as value_13:
                                value_12 = value_13
                        if value_12 is not None:
                            raise value_12
                    value_30 = local_t2p_l240_b2de68daa3_10.get()
                    _stmt_stack[-1].append(value_30)
                    value_31 = value_30
                local_t2p_l244_a1c0e986e2_31 = value_31
                _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_31)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l245_2dbae27358_32 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_34 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_36 = local_t2p_l239_4a1fc9c484_9.get()
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    local_t2p_l245_2dbae27358_32.value = value_39
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_35:
                                if value_35.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l246_0cb76d6b74_39 = _roots.bind(_Cell(value_35.value))
                                        with _roots.heap.statement_context:
                                            value_41 = None
                                            try:
                                                try:
                                                    def value_43():
                                                        with _roots.heap.statement_context:
                                                            value_44 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_46 = local_t2p_l239_4a1fc9c484_9.get()
                                                                        _stmt_stack[-1].append(value_46)
                                                                        value_47 = _Cell(value_46)
                                                                        _stmt_stack[-1].append(value_47)
                                                                        value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_47)
                                                                except _Thrown as value_45:
                                                                    if value_45.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l247_8ba40fafca_48 = _roots.bind(_Cell(value_45.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_45:
                                                                value_44 = value_45
                                                            if not isinstance(value_44, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_44):
                                                                        pass
                                                                except BaseException as value_45:
                                                                    value_44 = value_45
                                                            if value_44 is not None:
                                                                raise value_44
                                                    value_43()
                                                except _Thrown as value_42:
                                                    if value_42.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l248_babe08786a_49 = _roots.bind(_Cell(value_42.value))
                                                    else:
                                                        raise
                                            except BaseException as value_42:
                                                value_41 = value_42
                                            if not isinstance(value_41, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_41):
                                                        pass
                                                except BaseException as value_42:
                                                    value_41 = value_42
                                            if value_41 is not None:
                                                raise value_41
                                        _stmt_stack.append([])
                                        try:
                                            value_51 = local_t2p_l246_0cb76d6b74_39.get()
                                            _stmt_stack[-1].append(value_51)
                                            raise _Thrown("_exception_e18b50ad06c684", value_51, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_35:
                            value_34 = value_35
                        if not isinstance(value_34, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_34):
                                    pass
                            except BaseException as value_35:
                                value_34 = value_35
                        if value_34 is not None:
                            raise value_34
                    value_52 = local_t2p_l245_2dbae27358_32.get()
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
                local_t2p_l249_fdaedc4341_53 = value_53
                _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_53)
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l239_4a1fc9c484_9.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(2.0)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_56, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_59 = local_t2p_l244_a1c0e986e2_31
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = local_t2p_l244_a1c0e986e2_31
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = local_t2p_l233_e0ea624ee3_0.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("store")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_62, value_69)
                        value_71 = value_70
                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_71,))
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_73)
                        if value_74:
                            value_76 = local_t2p_l234_99f8724dff_1.get()
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                            _stmt_stack[-1].append(value_78)
                            value_75 = value_78
                        else:
                            with _roots.heap.scope_context:
                                try:
                                    value_79 = local_t2p_l249_fdaedc4341_53
                                    local_t2p_l250_56655f14ae_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l250_56655f14ae_79)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l250_56655f14ae_79
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = "getState"
                                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_82, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    local_t2p_l251_ee109d0e5e_86 = value_86
                                    _roots.scopes[-1].append(local_t2p_l251_ee109d0e5e_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l250_56655f14ae_79
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l251_ee109d0e5e_86
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_89, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l252_8ef0626be3_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l252_8ef0626be3_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = local_t2p_l252_8ef0626be3_92
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l250_56655f14ae_79
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l251_ee109d0e5e_86
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                with _roots.heap.scope_context:
                                    try:
                                        value_100 = _Vector([], 0)
                                        local_t2p_l253_976a7ba71d_100 = _roots.bind(_Cell(value_100))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_102 = _roots.keep(local_t2p_l253_976a7ba71d_100)
                                    value_103 = value_102
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_95, value_97, value_99, value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = value_105
                            value_75 = value_106
                        value_107 = _Cell(value_75)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _roots.keep(_Vector([value_60, value_107], 2))
                        local_t2p_l254_9eb1c5a67d_108 = _roots.bind(_Cell(value_108))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_110 = _roots.keep(local_t2p_l254_9eb1c5a67d_108)
                    value_111 = value_110
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_112)
                _stmt_stack[-1].append(value_113)
                raise _Return(value_113)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_9aecea19a3 = False
def fn____npm_cache_packages_087394cbb9aede56c3_9aecea19a3(state, local_t2p_l744_2ee26dfba0_0, local_t2p_l745_f8b0d923a9_1, local_t2p_l746_59fb67cb5d_2, local_t2p_l747_6887dac200_3, local_t2p_l748_c69dc87999_4, local_t2p_l749_43b5bcfde9_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_9aecea19a3"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_9aecea19a3, unit_232313f05355, unit_a28d0c353178, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_9aecea19a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_9aecea19a3 = True
    with state._heap.frame(state, (local_t2p_l744_2ee26dfba0_0, local_t2p_l745_f8b0d923a9_1, local_t2p_l746_59fb67cb5d_2, local_t2p_l747_6887dac200_3, local_t2p_l748_c69dc87999_4, local_t2p_l749_43b5bcfde9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("toThenable")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    try:
                        value_14 = local_t2p_l749_43b5bcfde9_5.get()
                        value_15 = _Cell(value_14)
                        value_16 = _Vector([value_15], 1)
                        local_t2p_l750_a99328a5cb_16 = _roots.bind(_Cell(value_16))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l750_a99328a5cb_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("toThenable")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_20, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l744_2ee26dfba0_0.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = _roots.keep(_Vector([value_30], 1))
                        local_t2p_l751_0ff01b33b6_31 = _roots.bind(_Cell(value_31))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l751_0ff01b33b6_31)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("toThenable(...)")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_35, value_36, value_37)
                _stmt_stack[-1].append(value_38)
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
            try:
                value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_39)
                return value_39
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f15b40501c = False
def fn____npm_cache_packages_087394cbb9aede56c3_f15b40501c(state, local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2, local_t2p_l839_a396722b54_3, local_t2p_l840_306f836722_4, local_t2p_l841_64d3f155f0_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f15b40501c"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f15b40501c, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f15b40501c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f15b40501c = True
    with state._heap.frame(state, (local_t2p_l836_70b0063153_0, local_t2p_l837_b176fe1916_1, local_t2p_l838_d87e7a1018_2, local_t2p_l839_a396722b54_3, local_t2p_l840_306f836722_4, local_t2p_l841_64d3f155f0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("console")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l842_6642327029_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l842_6642327029_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l842_6642327029_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "warn"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l843_fa5e63dcb0_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l843_fa5e63dcb0_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l842_6642327029_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l843_fa5e63dcb0_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l844_629c53ca5e_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l844_629c53ca5e_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l844_629c53ca5e_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l842_6642327029_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l843_fa5e63dcb0_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_30 = "[zustand persist middleware] Unable to update item '"
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l837_b176fe1916_1.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("name")
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = "', the given storage is currently unavailable."
                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_41, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_32, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _roots.keep(_Vector([value_48], 1))
                            local_t2p_l845_203952d32f_49 = _roots.bind(_Cell(value_49))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = _roots.keep(local_t2p_l845_203952d32f_49)
                        value_52 = value_51
                    value_53 = _Cell(value_52)
                    _stmt_stack[-1].append(value_53)
                    value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = value_54
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_56 = local_t2p_l836_70b0063153_0.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    try:
                        value_60 = _Vector([], 0)
                        local_t2p_l846_4f06959680_60 = _roots.bind(_Cell(value_60))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_62 = _roots.keep(local_t2p_l846_4f06959680_60)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l841_64d3f155f0_5.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_63, value_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_67 = _roots.keep(local_t2p_l846_4f06959680_60)
                    value_68 = value_67
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("set")
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(True)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_57, value_59, value_69, value_70, value_71)
                _stmt_stack[-1].append(value_72)
            except (_Return, _Thrown) as _stmt_error:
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
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_73)
                return value_73
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_5908797e9a = False
def fn____npm_cache_packages_087394cbb9aede56c3_5908797e9a(state, local_t2p_l1171_ea6239606a_0, local_t2p_l1172_1d2f792765_1, local_t2p_l1173_1088a66643_2, local_t2p_l1174_300cd6e339_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_5908797e9a"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_5908797e9a, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_5908797e9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_5908797e9a = True
    with state._heap.frame(state, (local_t2p_l1171_ea6239606a_0, local_t2p_l1172_1d2f792765_1, local_t2p_l1173_1088a66643_2, local_t2p_l1174_300cd6e339_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1171_ea6239606a_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                with _roots.heap.scope_context:
                    try:
                        value_11 = _Vector([], 0)
                        local_t2p_l1175_28e549dce9_11 = _roots.bind(_Cell(value_11))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = _roots.keep(local_t2p_l1175_28e549dce9_11)
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("hydrate")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_8, value_10, value_15, value_16, value_17)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_cc44503cd1 = False
def fn____npm_cache_packages_087394cbb9aede56c3_cc44503cd1(state, local_t2p_l1181_a60fc97425_0, local_t2p_l1182_251035fd7c_1, local_t2p_l1183_8fe28f77ba_2, local_t2p_l1184_b10d0301a2_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_cc44503cd1"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_cc44503cd1, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_cc44503cd1:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_cc44503cd1 = True
    with state._heap.frame(state, (local_t2p_l1181_a60fc97425_0, local_t2p_l1182_251035fd7c_1, local_t2p_l1183_8fe28f77ba_2, local_t2p_l1184_b10d0301a2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1181_a60fc97425_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_6)
                _stmt_stack[-1].append(value_7)
                _roots.operands[0].append(value_7)
                return value_7
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_087394cbb9aede56c3_0053d8c3ad(state, local_t2p_l1314_037bf3f312_0, local_t2p_l1315_6d85839cc5_1, local_t2p_l1316_94b83c0777_2, local_t2p_l1317_65ba9e4b78_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_0053d8c3ad"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l1317_65ba9e4b78_3.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l1314_037bf3f312_0, local_t2p_l1315_6d85839cc5_1, local_t2p_l1316_94b83c0777_2, local_t2p_l1317_65ba9e4b78_3, _leaf_result))

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5 = False
def fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5(state, local_t2p_l1518_a18278d261_0, local_t2p_l1519_3a6d5b8c39_1, local_t2p_l1520_c39725d8eb_2, local_t2p_l1521_01997123cb_3, local_t2p_l1522_212f692a1a_4, local_t2p_l1523_60ece38d42_5, local_t2p_l1524_0d5aecad37_6, local_t2p_l1525_6ce5f32d6a_7, local_t2p_l1526_ae5860fdbb_8):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5, unit_8b118f05f99e
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5 = True
    with state._heap.frame(state, (local_t2p_l1518_a18278d261_0, local_t2p_l1519_3a6d5b8c39_1, local_t2p_l1520_c39725d8eb_2, local_t2p_l1521_01997123cb_3, local_t2p_l1522_212f692a1a_4, local_t2p_l1523_60ece38d42_5, local_t2p_l1524_0d5aecad37_6, local_t2p_l1525_6ce5f32d6a_7, local_t2p_l1526_ae5860fdbb_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1518_a18278d261_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1519_3a6d5b8c39_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1520_c39725d8eb_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1521_01997123cb_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1522_212f692a1a_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1526_ae5860fdbb_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1523_60ece38d42_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1524_0d5aecad37_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_83fc432630(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_5535edc19c = False
def fn____npm_cache_packages_087394cbb9aede56c3_5535edc19c(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_5535edc19c"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_5535edc19c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_5535edc19c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_5535edc19c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("trackedConnections")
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f34a873120 = False
def fn____npm_cache_packages_087394cbb9aede56c3_f34a873120(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f34a873120"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f34a873120, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f34a873120:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f34a873120 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("extractConnectionInformation")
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
