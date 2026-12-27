# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_src_client_index_t_44ce284691 = False
def fn_packages_client_store_src_client_index_t_44ce284691(state, local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5):
    "Generated function: fn_packages_client_store_src_client_index_t_44ce284691"
    global _linked_fn_packages_client_store_src_client_index_t_44ce284691, unit_3d0c4d3b503e, unit_73e301235121, unit_9cf40e83cb9a, unit_ac2a4879f67a, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_src_client_index_t_44ce284691:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_src_client_index_t_44ce284691 = True
    with state._heap.frame(state, (local_t2p_l179_3f91bb9e57_0, local_t2p_l180_1b5db7117d_1, local_t2p_l181_d33c509333_2, local_t2p_l182_cadb927072_3, local_t2p_l183_c8ce4b4dfb_4, local_t2p_l184_b59a86a168_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = _Cell("Object")
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(True)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l185_cf50a3ed13_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_9)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_11 = local_t2p_l185_cf50a3ed13_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "hasOwn"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l186_9ff616a9ae_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_16)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_18 = local_t2p_l185_cf50a3ed13_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l186_9ff616a9ae_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l187_a8ac76b31e_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l187_a8ac76b31e_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l187_a8ac76b31e_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l185_cf50a3ed13_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l186_9ff616a9ae_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                try:
                                    value_30 = local_t2p_l180_1b5db7117d_1.get()
                                    value_31 = _Cell(value_30)
                                    value_32 = local_t2p_l184_b59a86a168_5.get()
                                    value_33 = _Cell(value_32)
                                    value_34 = _Vector([value_31, value_33], 2)
                                    local_t2p_l188_42f5e9db0d_34 = _roots.bind(_Cell(value_34))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_36 = _roots.keep(local_t2p_l188_42f5e9db0d_34)
                                value_37 = value_36
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_25, value_27, value_29, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = value_39
                        local_t2p_l189_8a5c294126_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l189_8a5c294126_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l189_8a5c294126_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_43)
                    if value_44:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_46 = _Cell("Object")
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(True)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l190_f685e4f0ec_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l190_f685e4f0ec_48)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_50 = local_t2p_l190_f685e4f0ec_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = "is"
                                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_52,))
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_51, value_54)
                                _stmt_stack[-1].append(value_55)
                                local_t2p_l191_cb775d94fb_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_55)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l190_f685e4f0ec_48
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = local_t2p_l191_cb775d94fb_55
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_58, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l192_b4c235048b_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l192_b4c235048b_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = local_t2p_l192_b4c235048b_61
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = local_t2p_l190_f685e4f0ec_48
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = local_t2p_l191_cb775d94fb_55
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_69 = _Cell("Reflect")
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell(True)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_69, value_70)
                                            _stmt_stack[-1].append(value_71)
                                            local_t2p_l193_447a231ebb_71 = value_71
                                            _roots.scopes[-1].append(local_t2p_l193_447a231ebb_71)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_73 = local_t2p_l193_447a231ebb_71
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = "get"
                                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_75,))
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_74, value_77)
                                            _stmt_stack[-1].append(value_78)
                                            local_t2p_l194_cfeac37c04_78 = value_78
                                            _roots.scopes[-1].append(local_t2p_l194_cfeac37c04_78)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_80 = local_t2p_l193_447a231ebb_71
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = local_t2p_l194_cfeac37c04_78
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_81, value_83)
                                            _stmt_stack[-1].append(value_84)
                                            local_t2p_l195_c327a541d6_84 = value_84
                                            _roots.scopes[-1].append(local_t2p_l195_c327a541d6_84)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_86 = local_t2p_l195_c327a541d6_84
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l193_447a231ebb_71
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l194_cfeac37c04_78
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        def value_92():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_93 = local_t2p_l179_3f91bb9e57_0.get()
                                                    value_94 = _Cell(value_93)
                                                    value_95 = local_t2p_l184_b59a86a168_5.get()
                                                    value_96 = _Cell(value_95)
                                                    value_97 = _Vector([value_94, value_96], 2)
                                                    local_t2p_l196_c7afb23433_97 = _roots.bind(_Cell(value_97))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_99 = _roots.keep(local_t2p_l196_c7afb23433_97)
                                                value_100 = value_99
                                            return value_100
                                        value_101 = _roots.keep(value_92())
                                        value_102 = _Cell(value_101)
                                        _stmt_stack[-1].append(value_102)
                                        value_103 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_87, value_89, value_91, value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = value_103
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_106 = _Cell("Reflect")
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(True)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_106, value_107)
                                            _stmt_stack[-1].append(value_108)
                                            local_t2p_l197_205f8a75d2_108 = value_108
                                            _roots.scopes[-1].append(local_t2p_l197_205f8a75d2_108)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_110 = local_t2p_l197_205f8a75d2_108
                                            value_111 = _Cell(value_110)
                                            _stmt_stack[-1].append(value_111)
                                            value_112 = "get"
                                            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_112,))
                                            _stmt_stack[-1].append(value_113)
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_111, value_114)
                                            _stmt_stack[-1].append(value_115)
                                            local_t2p_l198_da5bf2b888_115 = value_115
                                            _roots.scopes[-1].append(local_t2p_l198_da5bf2b888_115)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_117 = local_t2p_l197_205f8a75d2_108
                                            value_118 = _Cell(value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = local_t2p_l198_da5bf2b888_115
                                            value_120 = _Cell(value_119)
                                            _stmt_stack[-1].append(value_120)
                                            value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_118, value_120)
                                            _stmt_stack[-1].append(value_121)
                                            local_t2p_l199_7c77063e68_121 = value_121
                                            _roots.scopes[-1].append(local_t2p_l199_7c77063e68_121)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_123 = local_t2p_l199_7c77063e68_121
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l197_205f8a75d2_108
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = local_t2p_l198_da5bf2b888_115
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        def value_129():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_130 = local_t2p_l180_1b5db7117d_1.get()
                                                    value_131 = _Cell(value_130)
                                                    value_132 = local_t2p_l184_b59a86a168_5.get()
                                                    value_133 = _Cell(value_132)
                                                    value_134 = _Vector([value_131, value_133], 2)
                                                    local_t2p_l200_41909c15b8_134 = _roots.bind(_Cell(value_134))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_136 = _roots.keep(local_t2p_l200_41909c15b8_134)
                                                value_137 = value_136
                                            return value_137
                                        value_138 = _roots.keep(value_129())
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_124, value_126, value_128, value_139)
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = value_140
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _roots.keep(_Vector([value_105, value_142], 2))
                                    local_t2p_l201_6cec617665_143 = _roots.bind(_Cell(value_143))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_145 = _roots.keep(local_t2p_l201_6cec617665_143)
                                value_146 = value_145
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_64, value_66, value_68, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = value_148
                        value_45 = value_149
                    else:
                        value_150 = local_t2p_l189_8a5c294126_40
                        value_45 = value_150
                    value_151 = _roots.keep(value_45)
                _roots.operands[0].append(value_151)
                return value_151
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_src_client_index_t_373aa4d24d = False
def fn_packages_client_store_src_client_index_t_373aa4d24d(state, local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4):
    "Generated function: fn_packages_client_store_src_client_index_t_373aa4d24d"
    global _linked_fn_packages_client_store_src_client_index_t_373aa4d24d, unit_8bbb157562b1, unit_f3cec2912a92
    if not _linked_fn_packages_client_store_src_client_index_t_373aa4d24d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_c as unit_f3cec2912a92
        _linked_fn_packages_client_store_src_client_index_t_373aa4d24d = True
    with state._heap.frame(state, (local_t2p_l301_ffbfeb1fe0_0, local_t2p_l302_10e8864d93_1, local_t2p_l303_3e82642130_2, local_t2p_l304_f7bf752b09_3, local_t2p_l305_b60955803d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l301_ffbfeb1fe0_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l305_b60955803d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l302_10e8864d93_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l303_3e82642130_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l305_b60955803d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_00c6e6a7b8(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_packages_client_store_src_client_index_t_ac06811a03 = False
def fn_packages_client_store_src_client_index_t_ac06811a03(state, local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2, local_t2p_l559_2c535902bc_3):
    "Generated function: fn_packages_client_store_src_client_index_t_ac06811a03"
    global _linked_fn_packages_client_store_src_client_index_t_ac06811a03, unit_11a149723aa0, unit_8bbb157562b1
    if not _linked_fn_packages_client_store_src_client_index_t_ac06811a03:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_store_src_client_index_t_ac06811a03 = True
    with state._heap.frame(state, (local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2, local_t2p_l559_2c535902bc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l557_e2803761bd_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l559_2c535902bc_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l556_15b400df29_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l559_2c535902bc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l559_2c535902bc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_11a149723aa0.fn_packages_client_store_src_client_index_t_afa9e76cc4(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_packages_client_store_src_client_index_t_43e778d6b7 = False
def fn_packages_client_store_src_client_index_t_43e778d6b7(state) -> None:
    "Generated function: fn_packages_client_store_src_client_index_t_43e778d6b7"
    global _linked_fn_packages_client_store_src_client_index_t_43e778d6b7, unit_0a05ea1d6cc5, unit_5f1acd6a945c, unit_a0c58d14ad2f, unit_a2e5f9424655, unit_d8d0bbb06088, unit_fa6768f26563, unit_fc543a7604cb
    if not _linked_fn_packages_client_store_src_client_index_t_43e778d6b7:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_f as unit_0a05ea1d6cc5
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.src.client import index_65d28b8bbb as unit_a0c58d14ad2f
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_e as unit_a2e5f9424655
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_7 as unit_fc543a7604cb
        _linked_fn_packages_client_store_src_client_index_t_43e778d6b7 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_packages_client_store_src_client_index_t_db13b6df91.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_a420ac66a1(state)
                    def clone():
                        return value_3()
                    return _Function(unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_a420ac66a1, invoke, clone, state._function_code(unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_a420ac66a1), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_0a05ea1d6cc5.fn_packages_client_store_src_client_index_t_1c862bb021(state)
                    def clone():
                        return value_6()
                    return _Function(unit_0a05ea1d6cc5.fn_packages_client_store_src_client_index_t_1c862bb021, invoke, clone, state._function_code(unit_0a05ea1d6cc5.fn_packages_client_store_src_client_index_t_1c862bb021), (state, ))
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
                value_10 = state.global_packages_client_store_src_client_index_t_db13b6df91.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_4eec7605a8(state)
                    def clone():
                        return value_12()
                    return _Function(unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_4eec7605a8, invoke, clone, state._function_code(unit_a2e5f9424655.fn_packages_client_store_src_client_index_t_4eec7605a8), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_f1eccbfb68(state)
                    def clone():
                        return value_15()
                    return _Function(unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_f1eccbfb68, invoke, clone, state._function_code(unit_fc543a7604cb.fn_packages_client_store_src_client_index_t_f1eccbfb68), (state, ))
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
            _stmt_stack.append([])
            try:
                value_19 = state.global_packages_client_store_src_client_index_t_db13b6df91.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("packages/client/store/src/client/index.ts")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeReg_73546d8dfd(state, value_20, value_21)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_src_client_index_t_5508384b26 = False
def fn_packages_client_store_src_client_index_t_5508384b26(state):
    "Generated function: fn_packages_client_store_src_client_index_t_5508384b26"
    global _linked_fn_packages_client_store_src_client_index_t_5508384b26, unit_fa6768f26563
    if not _linked_fn_packages_client_store_src_client_index_t_5508384b26:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_src_client_index_t_5508384b26 = True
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
