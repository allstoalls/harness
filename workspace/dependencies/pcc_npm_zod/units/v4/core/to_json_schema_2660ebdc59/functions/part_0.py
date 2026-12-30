# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d = False
def fn____npm_cache_packages_e149b34141797f1bdf_901572c94d(state, local_t2p_l673_c96414d41c_0, local_t2p_l674_d1ce2788bf_1, local_t2p_l675_4094721b58_2, local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_901572c94d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b4498f1e517c, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_901572c94d = True
    with state._heap.frame(state, (local_t2p_l673_c96414d41c_0, local_t2p_l674_d1ce2788bf_1, local_t2p_l675_4094721b58_2, local_t2p_l676_0cbaeab165_3, local_t2p_l677_94601467aa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("ctx")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l678_6c87c6a3ff_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("def")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l679_59386d15de_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l678_6c87c6a3ff_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l677_94601467aa_4.get()
                        local_t2p_l680_60d4bff0cf_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l680_60d4bff0cf_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l680_60d4bff0cf_16
                    value_19 = value_18.tag
                    value_20 = value_19 == 0
                    value_21 = value_20
                    if not value_20:
                        value_22 = local_t2p_l680_60d4bff0cf_16
                        value_23 = value_22.tag
                        value_24 = value_23 == 1
                        value_21 = value_24
                    if value_21:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l681_68a5fc9c41_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l681_68a5fc9c41_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l681_68a5fc9c41_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell("seen")
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("Set")
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(True)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                with _roots.heap.scope_context:
                                    try:
                                        value_35 = _Vector([], 0)
                                        local_t2p_l682_ba80ab6d2f_35 = _roots.bind(_Cell(value_35))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_37 = _roots.keep(local_t2p_l682_ba80ab6d2f_35)
                                    value_38 = value_37
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_34, value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_29, value_30, value_41)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_43 = local_t2p_l681_68a5fc9c41_26
                            value_44 = value_43
                        value_25 = value_44
                    else:
                        value_45 = local_t2p_l680_60d4bff0cf_16
                        value_25 = value_45
                    value_46 = _roots.keep(value_25)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_15, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_49 = local_t2p_l678_6c87c6a3ff_8.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("seen")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l683_80b808841d_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l683_80b808841d_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l683_80b808841d_54
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = "has"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l684_6b13b4dad6_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l684_6b13b4dad6_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l683_80b808841d_54
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l684_6b13b4dad6_61
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l685_bed57af6b0_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l685_bed57af6b0_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = local_t2p_l685_bed57af6b0_67
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l683_80b808841d_54
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l684_6b13b4dad6_61
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    with _roots.heap.scope_context:
                        try:
                            value_75 = local_t2p_l676_0cbaeab165_3.get()
                            value_76 = _Cell(value_75)
                            value_77 = _Vector([value_76], 1)
                            local_t2p_l686_92366ffb5a_77 = _roots.bind(_Cell(value_77))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_79 = _roots.keep(local_t2p_l686_92366ffb5a_77)
                        value_80 = value_79
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                if value_85:
                    _stmt_stack.append([])
                    try:
                        value_86 = False
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                        _stmt_stack[-1].append(value_87)
                        raise _Return(value_87)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_88 = local_t2p_l678_6c87c6a3ff_8.get()
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell("seen")
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l687_bc56bf406b_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l687_bc56bf406b_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_95 = local_t2p_l687_bc56bf406b_93
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = "add"
                        value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_97,))
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_96, value_99)
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l688_493fa9e565_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l688_493fa9e565_100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l687_bc56bf406b_93
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l688_493fa9e565_100
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_103, value_105)
                        _stmt_stack[-1].append(value_106)
                        local_t2p_l689_b1b645e8d3_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l689_b1b645e8d3_106)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_108 = local_t2p_l689_b1b645e8d3_106
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    value_110 = local_t2p_l687_bc56bf406b_93
                    value_111 = _Cell(value_110)
                    _stmt_stack[-1].append(value_111)
                    value_112 = local_t2p_l688_493fa9e565_100
                    value_113 = _Cell(value_112)
                    _stmt_stack[-1].append(value_113)
                    with _roots.heap.scope_context:
                        try:
                            value_114 = local_t2p_l676_0cbaeab165_3.get()
                            value_115 = _Cell(value_114)
                            value_116 = _Vector([value_115], 1)
                            local_t2p_l690_e5fb00f723_116 = _roots.bind(_Cell(value_116))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_118 = _roots.keep(local_t2p_l690_e5fb00f723_116)
                        value_119 = value_118
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_109, value_111, value_113, value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = value_121
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l676_0cbaeab165_3.get()
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("_zod")
                _stmt_stack[-1].append(value_127)
                value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("def")
                _stmt_stack[-1].append(value_130)
                value_131 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_129, value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(value_131)
                _stmt_stack[-1].append(value_132)
                value_133 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_124, value_132)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_134 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell("type")
                _stmt_stack[-1].append(value_138)
                value_139 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_137, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = "transform"
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_140, value_143)
                value_145 = value_144
                value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                if value_148:
                    _stmt_stack.append([])
                    try:
                        value_149 = True
                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_149,))
                        _stmt_stack[-1].append(value_150)
                        raise _Return(value_150)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_151 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("type")
                _stmt_stack[-1].append(value_155)
                value_156 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_154, value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = "array"
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                _stmt_stack[-1].append(value_159)
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_157, value_160)
                value_162 = value_161
                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_162,))
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_164)
                if value_165:
                    _stmt_stack.append([])
                    try:
                        value_166 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(2.0)
                        _stmt_stack[-1].append(value_168)
                        value_169 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(True)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell(True)
                        _stmt_stack[-1].append(value_171)
                        def value_172():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_172()
                            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                        value_173 = _roots.keep(value_172())
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_166, value_167, value_168, value_169, value_170, value_171, value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_179 = local_t2p_l679_59386d15de_12.get()
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                                _stmt_stack[-1].append(value_181)
                                value_182 = _Cell(value_181)
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell("element")
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_182, value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = _Cell(value_184)
                                _stmt_stack[-1].append(value_185)
                                value_186 = local_t2p_l678_6c87c6a3ff_8.get()
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(value_186)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = _roots.keep(_Vector([value_185, value_189], 2))
                                local_t2p_l691_23161ab220_190 = _roots.bind(_Cell(value_190))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_192 = _roots.keep(local_t2p_l691_23161ab220_190)
                            value_193 = value_192
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_195)
                        value_196 = _Cell(True)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_176, value_178, value_194, value_195, value_196)
                        _stmt_stack[-1].append(value_197)
                        raise _Return(value_197)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_198 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_199)
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell("type")
                _stmt_stack[-1].append(value_202)
                value_203 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_201, value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = "set"
                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_205,))
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_204, value_207)
                value_209 = value_208
                value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_209,))
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_211)
                if value_212:
                    _stmt_stack.append([])
                    try:
                        value_213 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(2.0)
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                        _stmt_stack[-1].append(value_216)
                        value_217 = _Cell(True)
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(True)
                        _stmt_stack[-1].append(value_218)
                        def value_219():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_219()
                            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                        value_220 = _roots.keep(value_219())
                        value_221 = _Cell(value_220)
                        _stmt_stack[-1].append(value_221)
                        value_222 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_213, value_214, value_215, value_216, value_217, value_218, value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_224)
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_226 = local_t2p_l679_59386d15de_12.get()
                                _stmt_stack[-1].append(value_226)
                                value_227 = _Cell(value_226)
                                _stmt_stack[-1].append(value_227)
                                value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = _Cell("valueType")
                                _stmt_stack[-1].append(value_230)
                                value_231 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_229, value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = local_t2p_l678_6c87c6a3ff_8.get()
                                _stmt_stack[-1].append(value_233)
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = _roots.keep(_Vector([value_232, value_236], 2))
                                local_t2p_l692_134db50d7d_237 = _roots.bind(_Cell(value_237))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_239 = _roots.keep(local_t2p_l692_134db50d7d_237)
                            value_240 = value_239
                        value_241 = _Cell(value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(True)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_223, value_225, value_241, value_242, value_243)
                        _stmt_stack[-1].append(value_244)
                        raise _Return(value_244)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_245 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_245)
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = _Cell("type")
                _stmt_stack[-1].append(value_249)
                value_250 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_248, value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = "lazy"
                value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell(value_253)
                _stmt_stack[-1].append(value_254)
                value_255 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_251, value_254)
                value_256 = value_255
                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_256,))
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell(value_257)
                _stmt_stack[-1].append(value_258)
                value_259 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_258)
                if value_259:
                    _stmt_stack.append([])
                    try:
                        value_260 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell(2.0)
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell(True)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(True)
                        _stmt_stack[-1].append(value_265)
                        def value_266():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_266()
                            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                        value_267 = _roots.keep(value_266())
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_260, value_261, value_262, value_263, value_264, value_265, value_268)
                        _stmt_stack[-1].append(value_269)
                        value_270 = _Cell(value_269)
                        _stmt_stack[-1].append(value_270)
                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_273 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _Cell(value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_274)
                                        _stmt_stack[-1].append(value_275)
                                        local_t2p_l693_291882e2f9_275 = value_275
                                        _roots.scopes[-1].append(local_t2p_l693_291882e2f9_275)
                                    with _roots.heap.statement_context:
                                        value_277 = local_t2p_l693_291882e2f9_275
                                        value_278 = _Cell(value_277)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = "getter"
                                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _Cell(value_280)
                                        _stmt_stack[-1].append(value_281)
                                        value_282 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_278, value_281)
                                        _stmt_stack[-1].append(value_282)
                                        local_t2p_l694_4663863b8a_282 = value_282
                                        _roots.scopes[-1].append(local_t2p_l694_4663863b8a_282)
                                    with _roots.heap.statement_context:
                                        value_284 = local_t2p_l693_291882e2f9_275
                                        value_285 = _Cell(value_284)
                                        _stmt_stack[-1].append(value_285)
                                        value_286 = local_t2p_l694_4663863b8a_282
                                        value_287 = _Cell(value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_285, value_287)
                                        _stmt_stack[-1].append(value_288)
                                        local_t2p_l695_c036deef79_288 = value_288
                                        _roots.scopes[-1].append(local_t2p_l695_c036deef79_288)
                                    value_290 = local_t2p_l695_c036deef79_288
                                    value_291 = _Cell(value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = local_t2p_l693_291882e2f9_275
                                    value_293 = _Cell(value_292)
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = local_t2p_l694_4663863b8a_282
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_296 = _Vector([], 0)
                                            local_t2p_l696_cdc11a75b6_296 = _roots.bind(_Cell(value_296))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_298 = _roots.keep(local_t2p_l696_cdc11a75b6_296)
                                        value_299 = value_298
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_291, value_293, value_295, value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = value_301
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = local_t2p_l678_6c87c6a3ff_8.get()
                                _stmt_stack[-1].append(value_304)
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = _Cell(value_306)
                                _stmt_stack[-1].append(value_307)
                                value_308 = _roots.keep(_Vector([value_303, value_307], 2))
                                local_t2p_l697_7c5a81d2ed_308 = _roots.bind(_Cell(value_308))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_310 = _roots.keep(local_t2p_l697_7c5a81d2ed_308)
                            value_311 = value_310
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(True)
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_270, value_272, value_312, value_313, value_314)
                        _stmt_stack[-1].append(value_315)
                        raise _Return(value_315)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_316 = local_t2p_l679_59386d15de_12.get()
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_317)
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell("type")
                        _stmt_stack[-1].append(value_320)
                        value_321 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_319, value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = "promise"
                        value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_322, value_325)
                        value_327 = value_326
                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_327,))
                        _stmt_stack[-1].append(value_328)
                        local_t2p_l698_842daee19c_328 = _roots.bind(_Cell(value_328))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_330 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_330:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_331 = local_t2p_l698_842daee19c_328.get()
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_332)
                                    value_334 = not (value_333)
                                    if value_334:
                                        def value_335():
                                            with _roots.heap.statement_context:
                                                value_336 = local_t2p_l679_59386d15de_12.get()
                                                _stmt_stack[-1].append(value_336)
                                                value_337 = _Cell(value_336)
                                                _stmt_stack[-1].append(value_337)
                                                value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337)
                                                _stmt_stack[-1].append(value_338)
                                                value_339 = _Cell(value_338)
                                                _stmt_stack[-1].append(value_339)
                                                value_340 = _Cell("type")
                                                _stmt_stack[-1].append(value_340)
                                                value_341 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_339, value_340)
                                                _stmt_stack[-1].append(value_341)
                                                value_342 = _Cell(value_341)
                                                _stmt_stack[-1].append(value_342)
                                                value_343 = "optional"
                                                value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = _Cell(value_344)
                                                _stmt_stack[-1].append(value_345)
                                                value_346 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_342, value_345)
                                                value_347 = value_346
                                                value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_347,))
                                                _stmt_stack[-1].append(value_348)
                                                local_t2p_l698_842daee19c_328.value = value_348
                                        value_335()
                                    else:
                                        def value_349():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_349()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_350 = local_t2p_l698_842daee19c_328.get()
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = _Cell(value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_351)
                                    value_353 = not (value_352)
                                    if value_353:
                                        def value_354():
                                            with _roots.heap.statement_context:
                                                value_355 = local_t2p_l679_59386d15de_12.get()
                                                _stmt_stack[-1].append(value_355)
                                                value_356 = _Cell(value_355)
                                                _stmt_stack[-1].append(value_356)
                                                value_357 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_356)
                                                _stmt_stack[-1].append(value_357)
                                                value_358 = _Cell(value_357)
                                                _stmt_stack[-1].append(value_358)
                                                value_359 = _Cell("type")
                                                _stmt_stack[-1].append(value_359)
                                                value_360 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_358, value_359)
                                                _stmt_stack[-1].append(value_360)
                                                value_361 = _Cell(value_360)
                                                _stmt_stack[-1].append(value_361)
                                                value_362 = "nonoptional"
                                                value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_362,))
                                                _stmt_stack[-1].append(value_363)
                                                value_364 = _Cell(value_363)
                                                _stmt_stack[-1].append(value_364)
                                                value_365 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_361, value_364)
                                                value_366 = value_365
                                                value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_366,))
                                                _stmt_stack[-1].append(value_367)
                                                local_t2p_l698_842daee19c_328.value = value_367
                                        value_354()
                                    else:
                                        def value_368():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_368()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_369 = local_t2p_l698_842daee19c_328.get()
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_370)
                                    value_372 = not (value_371)
                                    if value_372:
                                        def value_373():
                                            with _roots.heap.statement_context:
                                                value_374 = local_t2p_l679_59386d15de_12.get()
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = _Cell(value_374)
                                                _stmt_stack[-1].append(value_375)
                                                value_376 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_375)
                                                _stmt_stack[-1].append(value_376)
                                                value_377 = _Cell(value_376)
                                                _stmt_stack[-1].append(value_377)
                                                value_378 = _Cell("type")
                                                _stmt_stack[-1].append(value_378)
                                                value_379 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_377, value_378)
                                                _stmt_stack[-1].append(value_379)
                                                value_380 = _Cell(value_379)
                                                _stmt_stack[-1].append(value_380)
                                                value_381 = "nullable"
                                                value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                                _stmt_stack[-1].append(value_382)
                                                value_383 = _Cell(value_382)
                                                _stmt_stack[-1].append(value_383)
                                                value_384 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_380, value_383)
                                                value_385 = value_384
                                                value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_385,))
                                                _stmt_stack[-1].append(value_386)
                                                local_t2p_l698_842daee19c_328.value = value_386
                                        value_373()
                                    else:
                                        def value_387():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_387()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_388 = local_t2p_l698_842daee19c_328.get()
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = _Cell(value_388)
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_389)
                                    value_391 = not (value_390)
                                    if value_391:
                                        def value_392():
                                            with _roots.heap.statement_context:
                                                value_393 = local_t2p_l679_59386d15de_12.get()
                                                _stmt_stack[-1].append(value_393)
                                                value_394 = _Cell(value_393)
                                                _stmt_stack[-1].append(value_394)
                                                value_395 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_394)
                                                _stmt_stack[-1].append(value_395)
                                                value_396 = _Cell(value_395)
                                                _stmt_stack[-1].append(value_396)
                                                value_397 = _Cell("type")
                                                _stmt_stack[-1].append(value_397)
                                                value_398 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_396, value_397)
                                                _stmt_stack[-1].append(value_398)
                                                value_399 = _Cell(value_398)
                                                _stmt_stack[-1].append(value_399)
                                                value_400 = "readonly"
                                                value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_400,))
                                                _stmt_stack[-1].append(value_401)
                                                value_402 = _Cell(value_401)
                                                _stmt_stack[-1].append(value_402)
                                                value_403 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_399, value_402)
                                                value_404 = value_403
                                                value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_404,))
                                                _stmt_stack[-1].append(value_405)
                                                local_t2p_l698_842daee19c_328.value = value_405
                                        value_392()
                                    else:
                                        def value_406():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_406()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_407 = local_t2p_l698_842daee19c_328.get()
                                    _stmt_stack[-1].append(value_407)
                                    value_408 = _Cell(value_407)
                                    _stmt_stack[-1].append(value_408)
                                    value_409 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_408)
                                    value_410 = not (value_409)
                                    if value_410:
                                        def value_411():
                                            with _roots.heap.statement_context:
                                                value_412 = local_t2p_l679_59386d15de_12.get()
                                                _stmt_stack[-1].append(value_412)
                                                value_413 = _Cell(value_412)
                                                _stmt_stack[-1].append(value_413)
                                                value_414 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_413)
                                                _stmt_stack[-1].append(value_414)
                                                value_415 = _Cell(value_414)
                                                _stmt_stack[-1].append(value_415)
                                                value_416 = _Cell("type")
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_415, value_416)
                                                _stmt_stack[-1].append(value_417)
                                                value_418 = _Cell(value_417)
                                                _stmt_stack[-1].append(value_418)
                                                value_419 = "default"
                                                value_420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_419,))
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = _Cell(value_420)
                                                _stmt_stack[-1].append(value_421)
                                                value_422 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_418, value_421)
                                                value_423 = value_422
                                                value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_423,))
                                                _stmt_stack[-1].append(value_424)
                                                local_t2p_l698_842daee19c_328.value = value_424
                                        value_411()
                                    else:
                                        def value_425():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_425()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_426 = local_t2p_l698_842daee19c_328.get()
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_427)
                                    value_429 = not (value_428)
                                    if value_429:
                                        def value_430():
                                            with _roots.heap.statement_context:
                                                value_431 = local_t2p_l679_59386d15de_12.get()
                                                _stmt_stack[-1].append(value_431)
                                                value_432 = _Cell(value_431)
                                                _stmt_stack[-1].append(value_432)
                                                value_433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_432)
                                                _stmt_stack[-1].append(value_433)
                                                value_434 = _Cell(value_433)
                                                _stmt_stack[-1].append(value_434)
                                                value_435 = _Cell("type")
                                                _stmt_stack[-1].append(value_435)
                                                value_436 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_434, value_435)
                                                _stmt_stack[-1].append(value_436)
                                                value_437 = _Cell(value_436)
                                                _stmt_stack[-1].append(value_437)
                                                value_438 = "prefault"
                                                value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
                                                _stmt_stack[-1].append(value_439)
                                                value_440 = _Cell(value_439)
                                                _stmt_stack[-1].append(value_440)
                                                value_441 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_437, value_440)
                                                value_442 = value_441
                                                value_443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_442,))
                                                _stmt_stack[-1].append(value_443)
                                                local_t2p_l698_842daee19c_328.value = value_443
                                        value_430()
                                    else:
                                        def value_444():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_444()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_445 = local_t2p_l698_842daee19c_328.get()
                                    _stmt_stack[-1].append(value_445)
                                    value_446 = _Cell(value_445)
                                    _stmt_stack[-1].append(value_446)
                                    value_447 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_446)
                                    value_448 = not (value_447)
                                    if value_448:
                                        def value_449():
                                            with _roots.heap.statement_context:
                                                value_450 = local_t2p_l679_59386d15de_12.get()
                                                _stmt_stack[-1].append(value_450)
                                                value_451 = _Cell(value_450)
                                                _stmt_stack[-1].append(value_451)
                                                value_452 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_451)
                                                _stmt_stack[-1].append(value_452)
                                                value_453 = _Cell(value_452)
                                                _stmt_stack[-1].append(value_453)
                                                value_454 = _Cell("type")
                                                _stmt_stack[-1].append(value_454)
                                                value_455 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_453, value_454)
                                                _stmt_stack[-1].append(value_455)
                                                value_456 = _Cell(value_455)
                                                _stmt_stack[-1].append(value_456)
                                                value_457 = "catch"
                                                value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
                                                _stmt_stack[-1].append(value_458)
                                                value_459 = _Cell(value_458)
                                                _stmt_stack[-1].append(value_459)
                                                value_460 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_456, value_459)
                                                value_461 = value_460
                                                value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_461,))
                                                _stmt_stack[-1].append(value_462)
                                                local_t2p_l698_842daee19c_328.value = value_462
                                        value_449()
                                    else:
                                        def value_463():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_463()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_464 = local_t2p_l698_842daee19c_328.get()
                    _stmt_stack[-1].append(value_464)
                    value_465 = value_464
                value_466 = _Cell(value_465)
                _stmt_stack[-1].append(value_466)
                value_467 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_466)
                if value_467:
                    _stmt_stack.append([])
                    try:
                        value_468 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                        _stmt_stack[-1].append(value_468)
                        value_469 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_469)
                        value_470 = _Cell(2.0)
                        _stmt_stack[-1].append(value_470)
                        value_471 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                        _stmt_stack[-1].append(value_471)
                        value_472 = _Cell(True)
                        _stmt_stack[-1].append(value_472)
                        value_473 = _Cell(True)
                        _stmt_stack[-1].append(value_473)
                        def value_474():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_474()
                            return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                        value_475 = _roots.keep(value_474())
                        value_476 = _Cell(value_475)
                        _stmt_stack[-1].append(value_476)
                        value_477 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_468, value_469, value_470, value_471, value_472, value_473, value_476)
                        _stmt_stack[-1].append(value_477)
                        value_478 = _Cell(value_477)
                        _stmt_stack[-1].append(value_478)
                        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_479)
                        value_480 = _Cell(value_479)
                        _stmt_stack[-1].append(value_480)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_481 = local_t2p_l679_59386d15de_12.get()
                                _stmt_stack[-1].append(value_481)
                                value_482 = _Cell(value_481)
                                _stmt_stack[-1].append(value_482)
                                value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_482)
                                _stmt_stack[-1].append(value_483)
                                value_484 = _Cell(value_483)
                                _stmt_stack[-1].append(value_484)
                                value_485 = _Cell("innerType")
                                _stmt_stack[-1].append(value_485)
                                value_486 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_484, value_485)
                                _stmt_stack[-1].append(value_486)
                                value_487 = _Cell(value_486)
                                _stmt_stack[-1].append(value_487)
                                value_488 = local_t2p_l678_6c87c6a3ff_8.get()
                                _stmt_stack[-1].append(value_488)
                                value_489 = _Cell(value_488)
                                _stmt_stack[-1].append(value_489)
                                value_490 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_489)
                                _stmt_stack[-1].append(value_490)
                                value_491 = _Cell(value_490)
                                _stmt_stack[-1].append(value_491)
                                value_492 = _roots.keep(_Vector([value_487, value_491], 2))
                                local_t2p_l699_7be156771c_492 = _roots.bind(_Cell(value_492))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_494 = _roots.keep(local_t2p_l699_7be156771c_492)
                            value_495 = value_494
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("isTransforming")
                        _stmt_stack[-1].append(value_497)
                        value_498 = _Cell(True)
                        _stmt_stack[-1].append(value_498)
                        value_499 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_478, value_480, value_496, value_497, value_498)
                        _stmt_stack[-1].append(value_499)
                        raise _Return(value_499)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_500 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_500)
                value_501 = _Cell(value_500)
                _stmt_stack[-1].append(value_501)
                value_502 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_501)
                _stmt_stack[-1].append(value_502)
                value_503 = _Cell(value_502)
                _stmt_stack[-1].append(value_503)
                value_504 = _Cell("type")
                _stmt_stack[-1].append(value_504)
                value_505 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_503, value_504)
                _stmt_stack[-1].append(value_505)
                value_506 = _Cell(value_505)
                _stmt_stack[-1].append(value_506)
                value_507 = "intersection"
                value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_507,))
                _stmt_stack[-1].append(value_508)
                value_509 = _Cell(value_508)
                _stmt_stack[-1].append(value_509)
                value_510 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_506, value_509)
                value_511 = value_510
                value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_511,))
                _stmt_stack[-1].append(value_512)
                value_513 = _Cell(value_512)
                _stmt_stack[-1].append(value_513)
                value_514 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_513)
                if value_514:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_515 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                _stmt_stack[-1].append(value_515)
                                value_516 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_516)
                                value_517 = _Cell(2.0)
                                _stmt_stack[-1].append(value_517)
                                value_518 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                _stmt_stack[-1].append(value_518)
                                value_519 = _Cell(True)
                                _stmt_stack[-1].append(value_519)
                                value_520 = _Cell(True)
                                _stmt_stack[-1].append(value_520)
                                def value_521():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_521()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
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
                                    with _roots.heap.statement_context:
                                        value_528 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_528)
                                        value_529 = _Cell(value_528)
                                        _stmt_stack[-1].append(value_529)
                                        value_530 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_529)
                                        _stmt_stack[-1].append(value_530)
                                        value_531 = _Cell(value_530)
                                        _stmt_stack[-1].append(value_531)
                                        value_532 = _Cell("left")
                                        _stmt_stack[-1].append(value_532)
                                        value_533 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_531, value_532)
                                        _stmt_stack[-1].append(value_533)
                                        value_534 = _Cell(value_533)
                                        _stmt_stack[-1].append(value_534)
                                        value_535 = local_t2p_l678_6c87c6a3ff_8.get()
                                        _stmt_stack[-1].append(value_535)
                                        value_536 = _Cell(value_535)
                                        _stmt_stack[-1].append(value_536)
                                        value_537 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_536)
                                        _stmt_stack[-1].append(value_537)
                                        value_538 = _Cell(value_537)
                                        _stmt_stack[-1].append(value_538)
                                        value_539 = _roots.keep(_Vector([value_534, value_538], 2))
                                        local_t2p_l700_7aaa304b72_539 = _roots.bind(_Cell(value_539))
                                    value_541 = _roots.keep(local_t2p_l700_7aaa304b72_539)
                                    value_542 = value_541
                                value_543 = _Cell(value_542)
                                _stmt_stack[-1].append(value_543)
                                value_544 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_544)
                                value_545 = _Cell(True)
                                _stmt_stack[-1].append(value_545)
                                value_546 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_525, value_527, value_543, value_544, value_545)
                                _stmt_stack[-1].append(value_546)
                                local_t2p_l701_5f794eb7c4_546 = value_546
                                _roots.scopes[-1].append(local_t2p_l701_5f794eb7c4_546)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_548 = local_t2p_l701_5f794eb7c4_546
                            value_549 = _Cell(value_548)
                            _stmt_stack[-1].append(value_549)
                            value_550 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_549)
                            if value_550:
                                value_552 = local_t2p_l701_5f794eb7c4_546
                                value_551 = value_552
                            else:
                                value_553 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                _stmt_stack[-1].append(value_553)
                                value_554 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_554)
                                value_555 = _Cell(2.0)
                                _stmt_stack[-1].append(value_555)
                                value_556 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                _stmt_stack[-1].append(value_556)
                                value_557 = _Cell(True)
                                _stmt_stack[-1].append(value_557)
                                value_558 = _Cell(True)
                                _stmt_stack[-1].append(value_558)
                                def value_559():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_559()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_560 = _roots.keep(value_559())
                                value_561 = _Cell(value_560)
                                _stmt_stack[-1].append(value_561)
                                value_562 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_553, value_554, value_555, value_556, value_557, value_558, value_561)
                                _stmt_stack[-1].append(value_562)
                                value_563 = _Cell(value_562)
                                _stmt_stack[-1].append(value_563)
                                value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_564)
                                value_565 = _Cell(value_564)
                                _stmt_stack[-1].append(value_565)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_566 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_566)
                                        value_567 = _Cell(value_566)
                                        _stmt_stack[-1].append(value_567)
                                        value_568 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_567)
                                        _stmt_stack[-1].append(value_568)
                                        value_569 = _Cell(value_568)
                                        _stmt_stack[-1].append(value_569)
                                        value_570 = _Cell("right")
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_569, value_570)
                                        _stmt_stack[-1].append(value_571)
                                        value_572 = _Cell(value_571)
                                        _stmt_stack[-1].append(value_572)
                                        value_573 = local_t2p_l678_6c87c6a3ff_8.get()
                                        _stmt_stack[-1].append(value_573)
                                        value_574 = _Cell(value_573)
                                        _stmt_stack[-1].append(value_574)
                                        value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_574)
                                        _stmt_stack[-1].append(value_575)
                                        value_576 = _Cell(value_575)
                                        _stmt_stack[-1].append(value_576)
                                        value_577 = _roots.keep(_Vector([value_572, value_576], 2))
                                        local_t2p_l702_aeca9e656a_577 = _roots.bind(_Cell(value_577))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_579 = _roots.keep(local_t2p_l702_aeca9e656a_577)
                                    value_580 = value_579
                                value_581 = _Cell(value_580)
                                _stmt_stack[-1].append(value_581)
                                value_582 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_582)
                                value_583 = _Cell(True)
                                _stmt_stack[-1].append(value_583)
                                value_584 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_563, value_565, value_581, value_582, value_583)
                                _stmt_stack[-1].append(value_584)
                                value_551 = value_584
                            value_585 = _roots.keep(value_551)
                        raise _Return(value_585)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_586 = local_t2p_l679_59386d15de_12.get()
                        _stmt_stack[-1].append(value_586)
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_587)
                        _stmt_stack[-1].append(value_588)
                        value_589 = _Cell(value_588)
                        _stmt_stack[-1].append(value_589)
                        value_590 = _Cell("type")
                        _stmt_stack[-1].append(value_590)
                        value_591 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_589, value_590)
                        _stmt_stack[-1].append(value_591)
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = "record"
                        value_594 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_593,))
                        _stmt_stack[-1].append(value_594)
                        value_595 = _Cell(value_594)
                        _stmt_stack[-1].append(value_595)
                        value_596 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_592, value_595)
                        value_597 = value_596
                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_597,))
                        _stmt_stack[-1].append(value_598)
                        local_t2p_l703_80f3c30de0_598 = value_598
                        _roots.scopes[-1].append(local_t2p_l703_80f3c30de0_598)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_600 = local_t2p_l703_80f3c30de0_598
                    value_601 = _Cell(value_600)
                    _stmt_stack[-1].append(value_601)
                    value_602 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_601)
                    if value_602:
                        value_604 = local_t2p_l703_80f3c30de0_598
                        value_603 = value_604
                    else:
                        value_605 = local_t2p_l679_59386d15de_12.get()
                        _stmt_stack[-1].append(value_605)
                        value_606 = _Cell(value_605)
                        _stmt_stack[-1].append(value_606)
                        value_607 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_606)
                        _stmt_stack[-1].append(value_607)
                        value_608 = _Cell(value_607)
                        _stmt_stack[-1].append(value_608)
                        value_609 = _Cell("type")
                        _stmt_stack[-1].append(value_609)
                        value_610 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_608, value_609)
                        _stmt_stack[-1].append(value_610)
                        value_611 = _Cell(value_610)
                        _stmt_stack[-1].append(value_611)
                        value_612 = "map"
                        value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_612,))
                        _stmt_stack[-1].append(value_613)
                        value_614 = _Cell(value_613)
                        _stmt_stack[-1].append(value_614)
                        value_615 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_611, value_614)
                        value_616 = value_615
                        value_617 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_616,))
                        _stmt_stack[-1].append(value_617)
                        value_603 = value_617
                    value_618 = _roots.keep(value_603)
                value_619 = _Cell(value_618)
                _stmt_stack[-1].append(value_619)
                value_620 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_619)
                if value_620:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_621 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                _stmt_stack[-1].append(value_621)
                                value_622 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_622)
                                value_623 = _Cell(2.0)
                                _stmt_stack[-1].append(value_623)
                                value_624 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                _stmt_stack[-1].append(value_624)
                                value_625 = _Cell(True)
                                _stmt_stack[-1].append(value_625)
                                value_626 = _Cell(True)
                                _stmt_stack[-1].append(value_626)
                                def value_627():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_627()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_628 = _roots.keep(value_627())
                                value_629 = _Cell(value_628)
                                _stmt_stack[-1].append(value_629)
                                value_630 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_621, value_622, value_623, value_624, value_625, value_626, value_629)
                                _stmt_stack[-1].append(value_630)
                                value_631 = _Cell(value_630)
                                _stmt_stack[-1].append(value_631)
                                value_632 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_632)
                                value_633 = _Cell(value_632)
                                _stmt_stack[-1].append(value_633)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_634 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_634)
                                        value_635 = _Cell(value_634)
                                        _stmt_stack[-1].append(value_635)
                                        value_636 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_635)
                                        _stmt_stack[-1].append(value_636)
                                        value_637 = _Cell(value_636)
                                        _stmt_stack[-1].append(value_637)
                                        value_638 = _Cell("keyType")
                                        _stmt_stack[-1].append(value_638)
                                        value_639 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_637, value_638)
                                        _stmt_stack[-1].append(value_639)
                                        value_640 = _Cell(value_639)
                                        _stmt_stack[-1].append(value_640)
                                        value_641 = local_t2p_l678_6c87c6a3ff_8.get()
                                        _stmt_stack[-1].append(value_641)
                                        value_642 = _Cell(value_641)
                                        _stmt_stack[-1].append(value_642)
                                        value_643 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_642)
                                        _stmt_stack[-1].append(value_643)
                                        value_644 = _Cell(value_643)
                                        _stmt_stack[-1].append(value_644)
                                        value_645 = _roots.keep(_Vector([value_640, value_644], 2))
                                        local_t2p_l704_98633b8250_645 = _roots.bind(_Cell(value_645))
                                    value_647 = _roots.keep(local_t2p_l704_98633b8250_645)
                                    value_648 = value_647
                                value_649 = _Cell(value_648)
                                _stmt_stack[-1].append(value_649)
                                value_650 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_650)
                                value_651 = _Cell(True)
                                _stmt_stack[-1].append(value_651)
                                value_652 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_631, value_633, value_649, value_650, value_651)
                                _stmt_stack[-1].append(value_652)
                                local_t2p_l705_e7f5534963_652 = value_652
                                _roots.scopes[-1].append(local_t2p_l705_e7f5534963_652)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_654 = local_t2p_l705_e7f5534963_652
                            value_655 = _Cell(value_654)
                            _stmt_stack[-1].append(value_655)
                            value_656 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_655)
                            if value_656:
                                value_658 = local_t2p_l705_e7f5534963_652
                                value_657 = value_658
                            else:
                                value_659 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                _stmt_stack[-1].append(value_659)
                                value_660 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_660)
                                value_661 = _Cell(2.0)
                                _stmt_stack[-1].append(value_661)
                                value_662 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                _stmt_stack[-1].append(value_662)
                                value_663 = _Cell(True)
                                _stmt_stack[-1].append(value_663)
                                value_664 = _Cell(True)
                                _stmt_stack[-1].append(value_664)
                                def value_665():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_665()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_666 = _roots.keep(value_665())
                                value_667 = _Cell(value_666)
                                _stmt_stack[-1].append(value_667)
                                value_668 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_659, value_660, value_661, value_662, value_663, value_664, value_667)
                                _stmt_stack[-1].append(value_668)
                                value_669 = _Cell(value_668)
                                _stmt_stack[-1].append(value_669)
                                value_670 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_670)
                                value_671 = _Cell(value_670)
                                _stmt_stack[-1].append(value_671)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_672 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_672)
                                        value_673 = _Cell(value_672)
                                        _stmt_stack[-1].append(value_673)
                                        value_674 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_673)
                                        _stmt_stack[-1].append(value_674)
                                        value_675 = _Cell(value_674)
                                        _stmt_stack[-1].append(value_675)
                                        value_676 = _Cell("valueType")
                                        _stmt_stack[-1].append(value_676)
                                        value_677 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_675, value_676)
                                        _stmt_stack[-1].append(value_677)
                                        value_678 = _Cell(value_677)
                                        _stmt_stack[-1].append(value_678)
                                        value_679 = local_t2p_l678_6c87c6a3ff_8.get()
                                        _stmt_stack[-1].append(value_679)
                                        value_680 = _Cell(value_679)
                                        _stmt_stack[-1].append(value_680)
                                        value_681 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_680)
                                        _stmt_stack[-1].append(value_681)
                                        value_682 = _Cell(value_681)
                                        _stmt_stack[-1].append(value_682)
                                        value_683 = _roots.keep(_Vector([value_678, value_682], 2))
                                        local_t2p_l706_09657225a7_683 = _roots.bind(_Cell(value_683))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_685 = _roots.keep(local_t2p_l706_09657225a7_683)
                                    value_686 = value_685
                                value_687 = _Cell(value_686)
                                _stmt_stack[-1].append(value_687)
                                value_688 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_688)
                                value_689 = _Cell(True)
                                _stmt_stack[-1].append(value_689)
                                value_690 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_669, value_671, value_687, value_688, value_689)
                                _stmt_stack[-1].append(value_690)
                                value_657 = value_690
                            value_691 = _roots.keep(value_657)
                        raise _Return(value_691)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_692 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_692)
                value_693 = _Cell(value_692)
                _stmt_stack[-1].append(value_693)
                value_694 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_693)
                _stmt_stack[-1].append(value_694)
                value_695 = _Cell(value_694)
                _stmt_stack[-1].append(value_695)
                value_696 = _Cell("type")
                _stmt_stack[-1].append(value_696)
                value_697 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_695, value_696)
                _stmt_stack[-1].append(value_697)
                value_698 = _Cell(value_697)
                _stmt_stack[-1].append(value_698)
                value_699 = "pipe"
                value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_699,))
                _stmt_stack[-1].append(value_700)
                value_701 = _Cell(value_700)
                _stmt_stack[-1].append(value_701)
                value_702 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_698, value_701)
                value_703 = value_702
                value_704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_703,))
                _stmt_stack[-1].append(value_704)
                value_705 = _Cell(value_704)
                _stmt_stack[-1].append(value_705)
                value_706 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_705)
                if value_706:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_707 = local_t2p_l676_0cbaeab165_3.get()
                                _stmt_stack[-1].append(value_707)
                                value_708 = _Cell(value_707)
                                _stmt_stack[-1].append(value_708)
                                value_709 = _Cell("_zod")
                                _stmt_stack[-1].append(value_709)
                                value_710 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_708, value_709)
                                _stmt_stack[-1].append(value_710)
                                value_711 = _Cell(value_710)
                                _stmt_stack[-1].append(value_711)
                                value_712 = _Cell("traits")
                                _stmt_stack[-1].append(value_712)
                                value_713 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_711, value_712)
                                _stmt_stack[-1].append(value_713)
                                local_t2p_l707_808941561b_713 = value_713
                                _roots.scopes[-1].append(local_t2p_l707_808941561b_713)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_715 = local_t2p_l707_808941561b_713
                                value_716 = _Cell(value_715)
                                _stmt_stack[-1].append(value_716)
                                value_717 = "has"
                                value_718 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_717,))
                                _stmt_stack[-1].append(value_718)
                                value_719 = _Cell(value_718)
                                _stmt_stack[-1].append(value_719)
                                value_720 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_716, value_719)
                                _stmt_stack[-1].append(value_720)
                                local_t2p_l708_5e30f2c0b4_720 = value_720
                                _roots.scopes[-1].append(local_t2p_l708_5e30f2c0b4_720)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_722 = local_t2p_l707_808941561b_713
                                value_723 = _Cell(value_722)
                                _stmt_stack[-1].append(value_723)
                                value_724 = local_t2p_l708_5e30f2c0b4_720
                                value_725 = _Cell(value_724)
                                _stmt_stack[-1].append(value_725)
                                value_726 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_723, value_725)
                                _stmt_stack[-1].append(value_726)
                                local_t2p_l709_b1faa52625_726 = value_726
                                _roots.scopes[-1].append(local_t2p_l709_b1faa52625_726)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_728 = local_t2p_l709_b1faa52625_726
                            value_729 = _Cell(value_728)
                            _stmt_stack[-1].append(value_729)
                            value_730 = local_t2p_l707_808941561b_713
                            value_731 = _Cell(value_730)
                            _stmt_stack[-1].append(value_731)
                            value_732 = local_t2p_l708_5e30f2c0b4_720
                            value_733 = _Cell(value_732)
                            _stmt_stack[-1].append(value_733)
                            with _roots.heap.scope_context:
                                try:
                                    value_734 = "$ZodCodec"
                                    value_735 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_734,))
                                    value_736 = _Cell(value_735)
                                    value_737 = _Vector([value_736], 1)
                                    local_t2p_l710_4392852b6a_737 = _roots.bind(_Cell(value_737))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_739 = _roots.keep(local_t2p_l710_4392852b6a_737)
                                value_740 = value_739
                            value_741 = _Cell(value_740)
                            _stmt_stack[-1].append(value_741)
                            value_742 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_729, value_731, value_733, value_741)
                            _stmt_stack[-1].append(value_742)
                            value_743 = value_742
                        value_744 = _Cell(value_743)
                        _stmt_stack[-1].append(value_744)
                        value_745 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_744)
                        if value_745:
                            _stmt_stack.append([])
                            try:
                                value_746 = True
                                value_747 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_746,))
                                _stmt_stack[-1].append(value_747)
                                raise _Return(value_747)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_748 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                _stmt_stack[-1].append(value_748)
                                value_749 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_749)
                                value_750 = _Cell(2.0)
                                _stmt_stack[-1].append(value_750)
                                value_751 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                _stmt_stack[-1].append(value_751)
                                value_752 = _Cell(True)
                                _stmt_stack[-1].append(value_752)
                                value_753 = _Cell(True)
                                _stmt_stack[-1].append(value_753)
                                def value_754():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_754()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_755 = _roots.keep(value_754())
                                value_756 = _Cell(value_755)
                                _stmt_stack[-1].append(value_756)
                                value_757 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_748, value_749, value_750, value_751, value_752, value_753, value_756)
                                _stmt_stack[-1].append(value_757)
                                value_758 = _Cell(value_757)
                                _stmt_stack[-1].append(value_758)
                                value_759 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_759)
                                value_760 = _Cell(value_759)
                                _stmt_stack[-1].append(value_760)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_761 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_761)
                                        value_762 = _Cell(value_761)
                                        _stmt_stack[-1].append(value_762)
                                        value_763 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_762)
                                        _stmt_stack[-1].append(value_763)
                                        value_764 = _Cell(value_763)
                                        _stmt_stack[-1].append(value_764)
                                        value_765 = _Cell("in")
                                        _stmt_stack[-1].append(value_765)
                                        value_766 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_764, value_765)
                                        _stmt_stack[-1].append(value_766)
                                        value_767 = _Cell(value_766)
                                        _stmt_stack[-1].append(value_767)
                                        value_768 = local_t2p_l678_6c87c6a3ff_8.get()
                                        _stmt_stack[-1].append(value_768)
                                        value_769 = _Cell(value_768)
                                        _stmt_stack[-1].append(value_769)
                                        value_770 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_769)
                                        _stmt_stack[-1].append(value_770)
                                        value_771 = _Cell(value_770)
                                        _stmt_stack[-1].append(value_771)
                                        value_772 = _roots.keep(_Vector([value_767, value_771], 2))
                                        local_t2p_l711_e6ca9a797e_772 = _roots.bind(_Cell(value_772))
                                    value_774 = _roots.keep(local_t2p_l711_e6ca9a797e_772)
                                    value_775 = value_774
                                value_776 = _Cell(value_775)
                                _stmt_stack[-1].append(value_776)
                                value_777 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_777)
                                value_778 = _Cell(True)
                                _stmt_stack[-1].append(value_778)
                                value_779 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_758, value_760, value_776, value_777, value_778)
                                _stmt_stack[-1].append(value_779)
                                local_t2p_l712_bf83713cf2_779 = value_779
                                _roots.scopes[-1].append(local_t2p_l712_bf83713cf2_779)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_781 = local_t2p_l712_bf83713cf2_779
                            value_782 = _Cell(value_781)
                            _stmt_stack[-1].append(value_782)
                            value_783 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_782)
                            if value_783:
                                value_785 = local_t2p_l712_bf83713cf2_779
                                value_784 = value_785
                            else:
                                value_786 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                _stmt_stack[-1].append(value_786)
                                value_787 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_787)
                                value_788 = _Cell(2.0)
                                _stmt_stack[-1].append(value_788)
                                value_789 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                _stmt_stack[-1].append(value_789)
                                value_790 = _Cell(True)
                                _stmt_stack[-1].append(value_790)
                                value_791 = _Cell(True)
                                _stmt_stack[-1].append(value_791)
                                def value_792():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_792()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_793 = _roots.keep(value_792())
                                value_794 = _Cell(value_793)
                                _stmt_stack[-1].append(value_794)
                                value_795 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_786, value_787, value_788, value_789, value_790, value_791, value_794)
                                _stmt_stack[-1].append(value_795)
                                value_796 = _Cell(value_795)
                                _stmt_stack[-1].append(value_796)
                                value_797 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_797)
                                value_798 = _Cell(value_797)
                                _stmt_stack[-1].append(value_798)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_799 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_799)
                                        value_800 = _Cell(value_799)
                                        _stmt_stack[-1].append(value_800)
                                        value_801 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_800)
                                        _stmt_stack[-1].append(value_801)
                                        value_802 = _Cell(value_801)
                                        _stmt_stack[-1].append(value_802)
                                        value_803 = _Cell("out")
                                        _stmt_stack[-1].append(value_803)
                                        value_804 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_802, value_803)
                                        _stmt_stack[-1].append(value_804)
                                        value_805 = _Cell(value_804)
                                        _stmt_stack[-1].append(value_805)
                                        value_806 = local_t2p_l678_6c87c6a3ff_8.get()
                                        _stmt_stack[-1].append(value_806)
                                        value_807 = _Cell(value_806)
                                        _stmt_stack[-1].append(value_807)
                                        value_808 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_807)
                                        _stmt_stack[-1].append(value_808)
                                        value_809 = _Cell(value_808)
                                        _stmt_stack[-1].append(value_809)
                                        value_810 = _roots.keep(_Vector([value_805, value_809], 2))
                                        local_t2p_l713_5ca124dbfe_810 = _roots.bind(_Cell(value_810))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_812 = _roots.keep(local_t2p_l713_5ca124dbfe_810)
                                    value_813 = value_812
                                value_814 = _Cell(value_813)
                                _stmt_stack[-1].append(value_814)
                                value_815 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_815)
                                value_816 = _Cell(True)
                                _stmt_stack[-1].append(value_816)
                                value_817 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_796, value_798, value_814, value_815, value_816)
                                _stmt_stack[-1].append(value_817)
                                value_784 = value_817
                            value_818 = _roots.keep(value_784)
                        raise _Return(value_818)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_819 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_819)
                value_820 = _Cell(value_819)
                _stmt_stack[-1].append(value_820)
                value_821 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_820)
                _stmt_stack[-1].append(value_821)
                value_822 = _Cell(value_821)
                _stmt_stack[-1].append(value_822)
                value_823 = _Cell("type")
                _stmt_stack[-1].append(value_823)
                value_824 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_822, value_823)
                _stmt_stack[-1].append(value_824)
                value_825 = _Cell(value_824)
                _stmt_stack[-1].append(value_825)
                value_826 = "object"
                value_827 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_826,))
                _stmt_stack[-1].append(value_827)
                value_828 = _Cell(value_827)
                _stmt_stack[-1].append(value_828)
                value_829 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_825, value_828)
                value_830 = value_829
                value_831 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_830,))
                _stmt_stack[-1].append(value_831)
                value_832 = _Cell(value_831)
                _stmt_stack[-1].append(value_832)
                value_833 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_832)
                if value_833:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_834 = _Cell("key")
                                _stmt_stack[-1].append(value_834)
                                value_835 = _Cell(False)
                                _stmt_stack[-1].append(value_835)
                                value_836 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_834, value_835)
                                _stmt_stack[-1].append(value_836)
                                local_t2p_l714_8cfc59fefb_836 = value_836
                                _roots.scopes[-1].append(local_t2p_l714_8cfc59fefb_836)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_838 = local_t2p_l679_59386d15de_12.get()
                                _stmt_stack[-1].append(value_838)
                                value_839 = _Cell(value_838)
                                _stmt_stack[-1].append(value_839)
                                value_840 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_839)
                                _stmt_stack[-1].append(value_840)
                                value_841 = _Cell(value_840)
                                _stmt_stack[-1].append(value_841)
                                value_842 = _Cell("shape")
                                _stmt_stack[-1].append(value_842)
                                value_843 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_841, value_842)
                                _stmt_stack[-1].append(value_843)
                                value_844 = _Cell(value_843)
                                _stmt_stack[-1].append(value_844)
                                value_845 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_844)
                                _stmt_stack[-1].append(value_845)
                                local_t2p_l715_cfe8407563_845 = _roots.bind(_Cell(value_845))
                            except (_Return, _Thrown) as _stmt_error:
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
                                        value_847 = local_t2p_l715_cfe8407563_845.get()
                                        _stmt_stack[-1].append(value_847)
                                        value_848 = _Cell(value_847)
                                        _stmt_stack[-1].append(value_848)
                                        value_849 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_848)
                                        value_850 = value_849
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    if not value_850:
                                        break
                                    try:
                                        def value_851():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_852 = _Cell("key")
                                                    _stmt_stack[-1].append(value_852)
                                                    value_853 = _Cell(False)
                                                    _stmt_stack[-1].append(value_853)
                                                    value_854 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_852, value_853)
                                                    _stmt_stack[-1].append(value_854)
                                                    local_t2p_l716_627dc18c6e_854 = value_854
                                                    _roots.scopes[-1].append(local_t2p_l716_627dc18c6e_854)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_856 = local_t2p_l716_627dc18c6e_854
                                                    value_857 = _Cell(value_856)
                                                    _stmt_stack[-1].append(value_857)
                                                    value_858 = local_t2p_l715_cfe8407563_845.get()
                                                    _stmt_stack[-1].append(value_858)
                                                    value_859 = _Cell(value_858)
                                                    _stmt_stack[-1].append(value_859)
                                                    value_860 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_859)
                                                    _stmt_stack[-1].append(value_860)
                                                    value_861 = _Cell(value_860)
                                                    _stmt_stack[-1].append(value_861)
                                                    value_862 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_857, value_861)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_863 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                                    _stmt_stack[-1].append(value_863)
                                                    value_864 = _Cell("isTransforming")
                                                    _stmt_stack[-1].append(value_864)
                                                    value_865 = _Cell(2.0)
                                                    _stmt_stack[-1].append(value_865)
                                                    value_866 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                                    _stmt_stack[-1].append(value_866)
                                                    value_867 = _Cell(True)
                                                    _stmt_stack[-1].append(value_867)
                                                    value_868 = _Cell(True)
                                                    _stmt_stack[-1].append(value_868)
                                                    def value_869():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_869()
                                                        return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                                    value_870 = _roots.keep(value_869())
                                                    value_871 = _Cell(value_870)
                                                    _stmt_stack[-1].append(value_871)
                                                    value_872 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_863, value_864, value_865, value_866, value_867, value_868, value_871)
                                                    _stmt_stack[-1].append(value_872)
                                                    value_873 = _Cell(value_872)
                                                    _stmt_stack[-1].append(value_873)
                                                    value_874 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_874)
                                                    value_875 = _Cell(value_874)
                                                    _stmt_stack[-1].append(value_875)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_876 = local_t2p_l679_59386d15de_12.get()
                                                            _stmt_stack[-1].append(value_876)
                                                            value_877 = _Cell(value_876)
                                                            _stmt_stack[-1].append(value_877)
                                                            value_878 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_877)
                                                            _stmt_stack[-1].append(value_878)
                                                            value_879 = _Cell(value_878)
                                                            _stmt_stack[-1].append(value_879)
                                                            value_880 = _Cell("shape")
                                                            _stmt_stack[-1].append(value_880)
                                                            value_881 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_879, value_880)
                                                            _stmt_stack[-1].append(value_881)
                                                            value_882 = _Cell(value_881)
                                                            _stmt_stack[-1].append(value_882)
                                                            value_883 = local_t2p_l716_627dc18c6e_854
                                                            value_884 = _Cell(value_883)
                                                            _stmt_stack[-1].append(value_884)
                                                            value_885 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_884)
                                                            _stmt_stack[-1].append(value_885)
                                                            value_886 = _Cell(value_885)
                                                            _stmt_stack[-1].append(value_886)
                                                            value_887 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_882, value_886)
                                                            _stmt_stack[-1].append(value_887)
                                                            value_888 = _Cell(value_887)
                                                            _stmt_stack[-1].append(value_888)
                                                            value_889 = local_t2p_l678_6c87c6a3ff_8.get()
                                                            _stmt_stack[-1].append(value_889)
                                                            value_890 = _Cell(value_889)
                                                            _stmt_stack[-1].append(value_890)
                                                            value_891 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_890)
                                                            _stmt_stack[-1].append(value_891)
                                                            value_892 = _Cell(value_891)
                                                            _stmt_stack[-1].append(value_892)
                                                            value_893 = _roots.keep(_Vector([value_888, value_892], 2))
                                                            local_t2p_l717_52e2ccf3b4_893 = _roots.bind(_Cell(value_893))
                                                        value_895 = _roots.keep(local_t2p_l717_52e2ccf3b4_893)
                                                        value_896 = value_895
                                                    value_897 = _Cell(value_896)
                                                    _stmt_stack[-1].append(value_897)
                                                    value_898 = _Cell("isTransforming")
                                                    _stmt_stack[-1].append(value_898)
                                                    value_899 = _Cell(True)
                                                    _stmt_stack[-1].append(value_899)
                                                    value_900 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_873, value_875, value_897, value_898, value_899)
                                                    _stmt_stack[-1].append(value_900)
                                                    value_901 = _Cell(value_900)
                                                    _stmt_stack[-1].append(value_901)
                                                    value_902 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_901)
                                                    if value_902:
                                                        with _roots.heap.statement_context:
                                                            value_903 = True
                                                            value_904 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_903,))
                                                            _stmt_stack[-1].append(value_904)
                                                            raise _Return(value_904)
                                                    else:
                                                        pass
                                        value_851()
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
                    _stmt_stack.append([])
                    try:
                        value_905 = False
                        value_906 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_905,))
                        _stmt_stack[-1].append(value_906)
                        raise _Return(value_906)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_907 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_907)
                value_908 = _Cell(value_907)
                _stmt_stack[-1].append(value_908)
                value_909 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_908)
                _stmt_stack[-1].append(value_909)
                value_910 = _Cell(value_909)
                _stmt_stack[-1].append(value_910)
                value_911 = _Cell("type")
                _stmt_stack[-1].append(value_911)
                value_912 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_910, value_911)
                _stmt_stack[-1].append(value_912)
                value_913 = _Cell(value_912)
                _stmt_stack[-1].append(value_913)
                value_914 = "union"
                value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_914,))
                _stmt_stack[-1].append(value_915)
                value_916 = _Cell(value_915)
                _stmt_stack[-1].append(value_916)
                value_917 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_913, value_916)
                value_918 = value_917
                value_919 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_918,))
                _stmt_stack[-1].append(value_919)
                value_920 = _Cell(value_919)
                _stmt_stack[-1].append(value_920)
                value_921 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_920)
                if value_921:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_922 = local_t2p_l679_59386d15de_12.get()
                                _stmt_stack[-1].append(value_922)
                                value_923 = _Cell(value_922)
                                _stmt_stack[-1].append(value_923)
                                value_924 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_923)
                                _stmt_stack[-1].append(value_924)
                                value_925 = _Cell(value_924)
                                _stmt_stack[-1].append(value_925)
                                value_926 = _Cell("options")
                                _stmt_stack[-1].append(value_926)
                                value_927 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_925, value_926)
                                _stmt_stack[-1].append(value_927)
                                value_928 = _Cell(value_927)
                                _stmt_stack[-1].append(value_928)
                                value_929 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_928)
                                _stmt_stack[-1].append(value_929)
                                local_t2p_l718_7619bdef54_929 = _roots.bind(_Cell(value_929))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_931 = local_t2p_l718_7619bdef54_929.get()
                                _stmt_stack[-1].append(value_931)
                                value_932 = _Cell(value_931)
                                _stmt_stack[-1].append(value_932)
                                value_933 = _Cell(0.0)
                                _stmt_stack[-1].append(value_933)
                                value_934 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_932, value_933)
                                local_t2p_l719_923b901014_934 = value_934
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_936 = None
                                try:
                                    try:
                                        def value_938():
                                            nonlocal local_t2p_l719_923b901014_934
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_939 = local_t2p_l719_923b901014_934
                                                        value_940 = value_939 >= 0.0
                                                        value_941 = value_940
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_941:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_942 = local_t2p_l718_7619bdef54_929.get()
                                                                _stmt_stack[-1].append(value_942)
                                                                value_943 = _Cell(value_942)
                                                                _stmt_stack[-1].append(value_943)
                                                                value_944 = local_t2p_l719_923b901014_934
                                                                value_945 = _Cell(value_944)
                                                                _stmt_stack[-1].append(value_945)
                                                                value_946 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_943, value_945)
                                                                _stmt_stack[-1].append(value_946)
                                                                local_t2p_l720_5eb1284116_946 = value_946
                                                                _roots.scopes[-1].append(local_t2p_l720_5eb1284116_946)
                                                            with _roots.heap.statement_context:
                                                                value_948 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                                                _stmt_stack[-1].append(value_948)
                                                                value_949 = _Cell("isTransforming")
                                                                _stmt_stack[-1].append(value_949)
                                                                value_950 = _Cell(2.0)
                                                                _stmt_stack[-1].append(value_950)
                                                                value_951 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                                                _stmt_stack[-1].append(value_951)
                                                                value_952 = _Cell(True)
                                                                _stmt_stack[-1].append(value_952)
                                                                value_953 = _Cell(True)
                                                                _stmt_stack[-1].append(value_953)
                                                                def value_954():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_954()
                                                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                                                value_955 = _roots.keep(value_954())
                                                                value_956 = _Cell(value_955)
                                                                _stmt_stack[-1].append(value_956)
                                                                value_957 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_948, value_949, value_950, value_951, value_952, value_953, value_956)
                                                                _stmt_stack[-1].append(value_957)
                                                                value_958 = _Cell(value_957)
                                                                _stmt_stack[-1].append(value_958)
                                                                value_959 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_959)
                                                                value_960 = _Cell(value_959)
                                                                _stmt_stack[-1].append(value_960)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_961 = local_t2p_l720_5eb1284116_946
                                                                        value_962 = _Cell(value_961)
                                                                        _stmt_stack[-1].append(value_962)
                                                                        value_963 = local_t2p_l678_6c87c6a3ff_8.get()
                                                                        _stmt_stack[-1].append(value_963)
                                                                        value_964 = _Cell(value_963)
                                                                        _stmt_stack[-1].append(value_964)
                                                                        value_965 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_964)
                                                                        _stmt_stack[-1].append(value_965)
                                                                        value_966 = _Cell(value_965)
                                                                        _stmt_stack[-1].append(value_966)
                                                                        value_967 = _roots.keep(_Vector([value_962, value_966], 2))
                                                                        local_t2p_l721_7cc20d5e03_967 = _roots.bind(_Cell(value_967))
                                                                    value_969 = _roots.keep(local_t2p_l721_7cc20d5e03_967)
                                                                    value_970 = value_969
                                                                value_971 = _Cell(value_970)
                                                                _stmt_stack[-1].append(value_971)
                                                                value_972 = _Cell("isTransforming")
                                                                _stmt_stack[-1].append(value_972)
                                                                value_973 = _Cell(True)
                                                                _stmt_stack[-1].append(value_973)
                                                                value_974 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_958, value_960, value_971, value_972, value_973)
                                                                _stmt_stack[-1].append(value_974)
                                                                value_975 = _Cell(value_974)
                                                                _stmt_stack[-1].append(value_975)
                                                                value_976 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_975)
                                                                if value_976:
                                                                    with _roots.heap.statement_context:
                                                                        value_977 = True
                                                                        value_978 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_977,))
                                                                        _stmt_stack[-1].append(value_978)
                                                                        raise _Return(value_978)
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_979 = local_t2p_l718_7619bdef54_929.get()
                                                            _stmt_stack[-1].append(value_979)
                                                            value_980 = _Cell(value_979)
                                                            _stmt_stack[-1].append(value_980)
                                                            value_981 = local_t2p_l719_923b901014_934
                                                            value_982 = value_981 + 1.0
                                                            value_983 = _Cell(value_982)
                                                            _stmt_stack[-1].append(value_983)
                                                            value_984 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_980, value_983)
                                                            local_t2p_l719_923b901014_934 = value_984
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_938()
                                    except _Thrown as value_937:
                                        if value_937.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l722_eadf510c11_984 = _roots.bind(_Cell(value_937.value))
                                                with _roots.heap.statement_context:
                                                    value_986 = None
                                                    try:
                                                        try:
                                                            def value_988():
                                                                nonlocal local_t2p_l719_923b901014_934
                                                                with _roots.heap.statement_context:
                                                                    value_989 = local_t2p_l718_7619bdef54_929.get()
                                                                    _stmt_stack[-1].append(value_989)
                                                                    value_990 = _Cell(value_989)
                                                                    _stmt_stack[-1].append(value_990)
                                                                    value_991 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_990)
                                                            value_988()
                                                        except _Thrown as value_987:
                                                            if value_987.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l723_b1605f31d7_991 = _roots.bind(_Cell(value_987.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_987:
                                                        value_986 = value_987
                                                    if not isinstance(value_986, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_986):
                                                                pass
                                                        except BaseException as value_987:
                                                            value_986 = value_987
                                                    if value_986 is not None:
                                                        raise value_986
                                                _stmt_stack.append([])
                                                try:
                                                    value_993 = local_t2p_l722_eadf510c11_984.get()
                                                    _stmt_stack[-1].append(value_993)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_993, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_937:
                                    value_936 = value_937
                                if not isinstance(value_936, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_936):
                                            def value_994():
                                                nonlocal local_t2p_l719_923b901014_934
                                                _stmt_stack.append([])
                                                try:
                                                    value_995 = local_t2p_l718_7619bdef54_929.get()
                                                    _stmt_stack[-1].append(value_995)
                                                    value_996 = _Cell(value_995)
                                                    _stmt_stack[-1].append(value_996)
                                                    value_997 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_996)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_994()
                                    except BaseException as value_937:
                                        value_936 = value_937
                                if value_936 is not None:
                                    raise value_936
                    _stmt_stack.append([])
                    try:
                        value_998 = False
                        value_999 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_998,))
                        _stmt_stack[-1].append(value_999)
                        raise _Return(value_999)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_1000 = local_t2p_l679_59386d15de_12.get()
                _stmt_stack[-1].append(value_1000)
                value_1001 = _Cell(value_1000)
                _stmt_stack[-1].append(value_1001)
                value_1002 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1001)
                _stmt_stack[-1].append(value_1002)
                value_1003 = _Cell(value_1002)
                _stmt_stack[-1].append(value_1003)
                value_1004 = _Cell("type")
                _stmt_stack[-1].append(value_1004)
                value_1005 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1003, value_1004)
                _stmt_stack[-1].append(value_1005)
                value_1006 = _Cell(value_1005)
                _stmt_stack[-1].append(value_1006)
                value_1007 = "tuple"
                value_1008 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1007,))
                _stmt_stack[-1].append(value_1008)
                value_1009 = _Cell(value_1008)
                _stmt_stack[-1].append(value_1009)
                value_1010 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1006, value_1009)
                value_1011 = value_1010
                value_1012 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1011,))
                _stmt_stack[-1].append(value_1012)
                value_1013 = _Cell(value_1012)
                _stmt_stack[-1].append(value_1013)
                value_1014 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1013)
                if value_1014:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1015 = local_t2p_l679_59386d15de_12.get()
                                _stmt_stack[-1].append(value_1015)
                                value_1016 = _Cell(value_1015)
                                _stmt_stack[-1].append(value_1016)
                                value_1017 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1016)
                                _stmt_stack[-1].append(value_1017)
                                value_1018 = _Cell(value_1017)
                                _stmt_stack[-1].append(value_1018)
                                value_1019 = _Cell("items")
                                _stmt_stack[-1].append(value_1019)
                                value_1020 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1018, value_1019)
                                _stmt_stack[-1].append(value_1020)
                                value_1021 = _Cell(value_1020)
                                _stmt_stack[-1].append(value_1021)
                                value_1022 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1021)
                                _stmt_stack[-1].append(value_1022)
                                local_t2p_l724_f6c3da6884_1022 = _roots.bind(_Cell(value_1022))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1024 = local_t2p_l724_f6c3da6884_1022.get()
                                _stmt_stack[-1].append(value_1024)
                                value_1025 = _Cell(value_1024)
                                _stmt_stack[-1].append(value_1025)
                                value_1026 = _Cell(0.0)
                                _stmt_stack[-1].append(value_1026)
                                value_1027 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1025, value_1026)
                                local_t2p_l725_4c74794d5e_1027 = value_1027
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_1029 = None
                                try:
                                    try:
                                        def value_1031():
                                            nonlocal local_t2p_l725_4c74794d5e_1027
                                            with _roots.heap.statement_context:
                                                while True:
                                                    try:
                                                        value_1032 = local_t2p_l725_4c74794d5e_1027
                                                        value_1033 = value_1032 >= 0.0
                                                        value_1034 = value_1033
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    if not value_1034:
                                                        break
                                                    try:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1035 = local_t2p_l724_f6c3da6884_1022.get()
                                                                _stmt_stack[-1].append(value_1035)
                                                                value_1036 = _Cell(value_1035)
                                                                _stmt_stack[-1].append(value_1036)
                                                                value_1037 = local_t2p_l725_4c74794d5e_1027
                                                                value_1038 = _Cell(value_1037)
                                                                _stmt_stack[-1].append(value_1038)
                                                                value_1039 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1036, value_1038)
                                                                _stmt_stack[-1].append(value_1039)
                                                                local_t2p_l726_e7c44aaf9c_1039 = value_1039
                                                                _roots.scopes[-1].append(local_t2p_l726_e7c44aaf9c_1039)
                                                            with _roots.heap.statement_context:
                                                                value_1041 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                                                _stmt_stack[-1].append(value_1041)
                                                                value_1042 = _Cell("isTransforming")
                                                                _stmt_stack[-1].append(value_1042)
                                                                value_1043 = _Cell(2.0)
                                                                _stmt_stack[-1].append(value_1043)
                                                                value_1044 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                                                _stmt_stack[-1].append(value_1044)
                                                                value_1045 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1045)
                                                                value_1046 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1046)
                                                                def value_1047():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_1047()
                                                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                                                value_1048 = _roots.keep(value_1047())
                                                                value_1049 = _Cell(value_1048)
                                                                _stmt_stack[-1].append(value_1049)
                                                                value_1050 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1041, value_1042, value_1043, value_1044, value_1045, value_1046, value_1049)
                                                                _stmt_stack[-1].append(value_1050)
                                                                value_1051 = _Cell(value_1050)
                                                                _stmt_stack[-1].append(value_1051)
                                                                value_1052 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_1052)
                                                                value_1053 = _Cell(value_1052)
                                                                _stmt_stack[-1].append(value_1053)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_1054 = local_t2p_l726_e7c44aaf9c_1039
                                                                        value_1055 = _Cell(value_1054)
                                                                        _stmt_stack[-1].append(value_1055)
                                                                        value_1056 = local_t2p_l678_6c87c6a3ff_8.get()
                                                                        _stmt_stack[-1].append(value_1056)
                                                                        value_1057 = _Cell(value_1056)
                                                                        _stmt_stack[-1].append(value_1057)
                                                                        value_1058 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1057)
                                                                        _stmt_stack[-1].append(value_1058)
                                                                        value_1059 = _Cell(value_1058)
                                                                        _stmt_stack[-1].append(value_1059)
                                                                        value_1060 = _roots.keep(_Vector([value_1055, value_1059], 2))
                                                                        local_t2p_l727_e2574c6b2b_1060 = _roots.bind(_Cell(value_1060))
                                                                    value_1062 = _roots.keep(local_t2p_l727_e2574c6b2b_1060)
                                                                    value_1063 = value_1062
                                                                value_1064 = _Cell(value_1063)
                                                                _stmt_stack[-1].append(value_1064)
                                                                value_1065 = _Cell("isTransforming")
                                                                _stmt_stack[-1].append(value_1065)
                                                                value_1066 = _Cell(True)
                                                                _stmt_stack[-1].append(value_1066)
                                                                value_1067 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1051, value_1053, value_1064, value_1065, value_1066)
                                                                _stmt_stack[-1].append(value_1067)
                                                                value_1068 = _Cell(value_1067)
                                                                _stmt_stack[-1].append(value_1068)
                                                                value_1069 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1068)
                                                                if value_1069:
                                                                    with _roots.heap.statement_context:
                                                                        value_1070 = True
                                                                        value_1071 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1070,))
                                                                        _stmt_stack[-1].append(value_1071)
                                                                        raise _Return(value_1071)
                                                                else:
                                                                    pass
                                                    except _Continue:
                                                        pass
                                                    except _Break:
                                                        break
                                                    try:
                                                        with _roots.heap.statement_context:
                                                            value_1072 = local_t2p_l724_f6c3da6884_1022.get()
                                                            _stmt_stack[-1].append(value_1072)
                                                            value_1073 = _Cell(value_1072)
                                                            _stmt_stack[-1].append(value_1073)
                                                            value_1074 = local_t2p_l725_4c74794d5e_1027
                                                            value_1075 = value_1074 + 1.0
                                                            value_1076 = _Cell(value_1075)
                                                            _stmt_stack[-1].append(value_1076)
                                                            value_1077 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1073, value_1076)
                                                            local_t2p_l725_4c74794d5e_1027 = value_1077
                                                    except _Continue:
                                                        continue
                                                    except _Break:
                                                        break
                                        value_1031()
                                    except _Thrown as value_1030:
                                        if value_1030.type_key == "_exception_e18b50ad06c684":
                                            with _roots.heap.scope_context:
                                                local_t2p_l728_caa1846780_1077 = _roots.bind(_Cell(value_1030.value))
                                                with _roots.heap.statement_context:
                                                    value_1079 = None
                                                    try:
                                                        try:
                                                            def value_1081():
                                                                nonlocal local_t2p_l725_4c74794d5e_1027
                                                                with _roots.heap.statement_context:
                                                                    value_1082 = local_t2p_l724_f6c3da6884_1022.get()
                                                                    _stmt_stack[-1].append(value_1082)
                                                                    value_1083 = _Cell(value_1082)
                                                                    _stmt_stack[-1].append(value_1083)
                                                                    value_1084 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1083)
                                                            value_1081()
                                                        except _Thrown as value_1080:
                                                            if value_1080.type_key == "_exception_e18b50ad06c684":
                                                                with _roots.heap.scope_context:
                                                                    local_t2p_l729_b24802e782_1084 = _roots.bind(_Cell(value_1080.value))
                                                            else:
                                                                raise
                                                    except BaseException as value_1080:
                                                        value_1079 = value_1080
                                                    if not isinstance(value_1079, (_Exit, _Abort)):
                                                        try:
                                                            with _Unwinding(state, value_1079):
                                                                pass
                                                        except BaseException as value_1080:
                                                            value_1079 = value_1080
                                                    if value_1079 is not None:
                                                        raise value_1079
                                                _stmt_stack.append([])
                                                try:
                                                    value_1086 = local_t2p_l728_caa1846780_1077.get()
                                                    _stmt_stack[-1].append(value_1086)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_1086, True)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                except BaseException as value_1030:
                                    value_1029 = value_1030
                                if not isinstance(value_1029, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_1029):
                                            def value_1087():
                                                nonlocal local_t2p_l725_4c74794d5e_1027
                                                _stmt_stack.append([])
                                                try:
                                                    value_1088 = local_t2p_l724_f6c3da6884_1022.get()
                                                    _stmt_stack[-1].append(value_1088)
                                                    value_1089 = _Cell(value_1088)
                                                    _stmt_stack[-1].append(value_1089)
                                                    value_1090 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1089)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_1087()
                                    except BaseException as value_1030:
                                        value_1029 = value_1030
                                if value_1029 is not None:
                                    raise value_1029
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_1091 = local_t2p_l679_59386d15de_12.get()
                                _stmt_stack[-1].append(value_1091)
                                value_1092 = _Cell(value_1091)
                                _stmt_stack[-1].append(value_1092)
                                value_1093 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1092)
                                _stmt_stack[-1].append(value_1093)
                                value_1094 = _Cell(value_1093)
                                _stmt_stack[-1].append(value_1094)
                                value_1095 = _Cell("rest")
                                _stmt_stack[-1].append(value_1095)
                                value_1096 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1094, value_1095)
                                _stmt_stack[-1].append(value_1096)
                                local_t2p_l730_a369769739_1096 = value_1096
                                _roots.scopes[-1].append(local_t2p_l730_a369769739_1096)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1098 = local_t2p_l730_a369769739_1096
                            value_1099 = _Cell(value_1098)
                            _stmt_stack[-1].append(value_1099)
                            value_1100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1099)
                            if value_1100:
                                value_1102 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:26344")
                                _stmt_stack[-1].append(value_1102)
                                value_1103 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_1103)
                                value_1104 = _Cell(2.0)
                                _stmt_stack[-1].append(value_1104)
                                value_1105 = _Cell("function isTransforming(_schema, _ctx) {\n    const ctx = _ctx ?? { seen: new Set() };\n    if (ctx.seen.has(_schema))\n        return false;\n    ctx.seen.add(_schema);\n    const def = _schema._zod.def;\n    if (def.type === \"transform\")\n        return true;\n    if (def.type === \"array\")\n        return isTransforming(def.element, ctx);\n    if (def.type === \"set\")\n        return isTransforming(def.valueType, ctx);\n    if (def.type === \"lazy\")\n        return isTransforming(def.getter(), ctx);\n    if (def.type === \"promise\" ||\n        def.type === \"optional\" ||\n        def.type === \"nonoptional\" ||\n        def.type === \"nullable\" ||\n        def.type === \"readonly\" ||\n        def.type === \"default\" ||\n        def.type === \"prefault\" ||\n        def.type === \"catch\") {\n        return isTransforming(def.innerType, ctx);\n    }\n    if (def.type === \"intersection\") {\n        return isTransforming(def.left, ctx) || isTransforming(def.right, ctx);\n    }\n    if (def.type === \"record\" || def.type === \"map\") {\n        return isTransforming(def.keyType, ctx) || isTransforming(def.valueType, ctx);\n    }\n    if (def.type === \"pipe\") {\n        if (_schema._zod.traits.has(\"$ZodCodec\"))\n            return true;\n        return isTransforming(def.in, ctx) || isTransforming(def.out, ctx);\n    }\n    if (def.type === \"object\") {\n        for (const key in def.shape) {\n            if (isTransforming(def.shape[key], ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"union\") {\n        for (const option of def.options) {\n            if (isTransforming(option, ctx))\n                return true;\n        }\n        return false;\n    }\n    if (def.type === \"tuple\") {\n        for (const item of def.items) {\n            if (isTransforming(item, ctx))\n                return true;\n        }\n        if (def.rest && isTransforming(def.rest, ctx))\n            return true;\n        return false;\n    }\n    return false;\n}")
                                _stmt_stack[-1].append(value_1105)
                                value_1106 = _Cell(True)
                                _stmt_stack[-1].append(value_1106)
                                value_1107 = _Cell(True)
                                _stmt_stack[-1].append(value_1107)
                                def value_1108():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_1108()
                                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_6ce2c06eaa), (state, ))
                                value_1109 = _roots.keep(value_1108())
                                value_1110 = _Cell(value_1109)
                                _stmt_stack[-1].append(value_1110)
                                value_1111 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1102, value_1103, value_1104, value_1105, value_1106, value_1107, value_1110)
                                _stmt_stack[-1].append(value_1111)
                                value_1112 = _Cell(value_1111)
                                _stmt_stack[-1].append(value_1112)
                                value_1113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_1113)
                                value_1114 = _Cell(value_1113)
                                _stmt_stack[-1].append(value_1114)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1115 = local_t2p_l679_59386d15de_12.get()
                                        _stmt_stack[-1].append(value_1115)
                                        value_1116 = _Cell(value_1115)
                                        _stmt_stack[-1].append(value_1116)
                                        value_1117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1116)
                                        _stmt_stack[-1].append(value_1117)
                                        value_1118 = _Cell(value_1117)
                                        _stmt_stack[-1].append(value_1118)
                                        value_1119 = _Cell("rest")
                                        _stmt_stack[-1].append(value_1119)
                                        value_1120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1118, value_1119)
                                        _stmt_stack[-1].append(value_1120)
                                        value_1121 = _Cell(value_1120)
                                        _stmt_stack[-1].append(value_1121)
                                        value_1122 = local_t2p_l678_6c87c6a3ff_8.get()
                                        _stmt_stack[-1].append(value_1122)
                                        value_1123 = _Cell(value_1122)
                                        _stmt_stack[-1].append(value_1123)
                                        value_1124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1123)
                                        _stmt_stack[-1].append(value_1124)
                                        value_1125 = _Cell(value_1124)
                                        _stmt_stack[-1].append(value_1125)
                                        value_1126 = _roots.keep(_Vector([value_1121, value_1125], 2))
                                        local_t2p_l731_e461b371ea_1126 = _roots.bind(_Cell(value_1126))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1128 = _roots.keep(local_t2p_l731_e461b371ea_1126)
                                    value_1129 = value_1128
                                value_1130 = _Cell(value_1129)
                                _stmt_stack[-1].append(value_1130)
                                value_1131 = _Cell("isTransforming")
                                _stmt_stack[-1].append(value_1131)
                                value_1132 = _Cell(True)
                                _stmt_stack[-1].append(value_1132)
                                value_1133 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1112, value_1114, value_1130, value_1131, value_1132)
                                _stmt_stack[-1].append(value_1133)
                                value_1101 = value_1133
                            else:
                                value_1134 = local_t2p_l730_a369769739_1096
                                value_1101 = value_1134
                            value_1135 = _roots.keep(value_1101)
                        value_1136 = _Cell(value_1135)
                        _stmt_stack[-1].append(value_1136)
                        value_1137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1136)
                        if value_1137:
                            _stmt_stack.append([])
                            try:
                                value_1138 = True
                                value_1139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1138,))
                                _stmt_stack[-1].append(value_1139)
                                raise _Return(value_1139)
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_1140 = False
                        value_1141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1140,))
                        _stmt_stack[-1].append(value_1141)
                        raise _Return(value_1141)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1142 = False
                value_1143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1142,))
                _stmt_stack[-1].append(value_1143)
                raise _Return(value_1143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1144)
                raise _Return(value_1144)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52(state, local_t2p_l738_fd51c84d26_0, local_t2p_l739_4aee615c49_1, local_t2p_l740_230f100a43_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e1ccc0d52 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
            _leaf_result = value_4
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l738_fd51c84d26_0, local_t2p_l739_4aee615c49_1, local_t2p_l740_230f100a43_2, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, local_t2p_l745_f8b0d923a9_0, local_t2p_l746_59fb67cb5d_1, local_t2p_l747_6887dac200_2, local_t2p_l748_c69dc87999_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, unit_c5fed1039dd5, unit_d9bcd139abe3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_c as unit_d9bcd139abe3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f = True
    with state._heap.frame(state, (local_t2p_l745_f8b0d923a9_0, local_t2p_l746_59fb67cb5d_1, local_t2p_l747_6887dac200_2, local_t2p_l748_c69dc87999_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l746_59fb67cb5d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l748_c69dc87999_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l745_f8b0d923a9_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l748_c69dc87999_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l748_c69dc87999_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l748_c69dc87999_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_d9bcd139abe3.fn____npm_cache_packages_e149b34141797f1bdf_34346c82f8(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6(state, local_t2p_l769_9461ad846f_0, local_t2p_l770_844ab64cac_1, local_t2p_l771_ef86241590_2, local_t2p_l772_01e028b4d2_3, local_t2p_l773_25a2d54c13_4, local_t2p_l774_f1bfee5ad1_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7a70858af028, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_a as unit_7a70858af028
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b1ec0abe6 = True
    with state._heap.frame(state, (local_t2p_l769_9461ad846f_0, local_t2p_l770_844ab64cac_1, local_t2p_l771_ef86241590_2, local_t2p_l772_01e028b4d2_3, local_t2p_l773_25a2d54c13_4, local_t2p_l774_f1bfee5ad1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("defsSegment")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l775_706758f197_9 = value_9
                _roots.scopes[-1].append(local_t2p_l775_706758f197_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("uriPrefix")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l776_8a3d472d54_13 = value_13
                _roots.scopes[-1].append(local_t2p_l776_8a3d472d54_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("defUriPrefix")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l777_73013fae5a_17 = value_17
                _roots.scopes[-1].append(local_t2p_l777_73013fae5a_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("defId")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l778_53aa33fb10_21 = value_21
                _roots.scopes[-1].append(local_t2p_l778_53aa33fb10_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l775_706758f197_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l769_9461ad846f_0.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("target")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = "draft-2020-12"
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_29, value_32)
                value_34 = value_33
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                if value_37:
                    value_39 = "$defs"
                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                    _stmt_stack[-1].append(value_40)
                    value_38 = value_40
                else:
                    value_41 = "definitions"
                    value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                    _stmt_stack[-1].append(value_42)
                    value_38 = value_42
                value_43 = _Cell(value_38)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_43)
            except (_Return, _Thrown) as _stmt_error:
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
                value_45 = local_t2p_l769_9461ad846f_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("external")
                _stmt_stack[-1].append(value_47)
                value_48 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = _Cell("externalId")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_51, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l779_c8c1da2317_53 = _roots.bind(_Cell(value_53))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = _Cell("uriGenerator")
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(False)
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            local_t2p_l780_fbfd6948bc_57 = value_57
                            _roots.scopes[-1].append(local_t2p_l780_fbfd6948bc_57)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_59 = _Cell("id")
                            _stmt_stack[-1].append(value_59)
                            value_60 = _Cell(False)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_59, value_60)
                            _stmt_stack[-1].append(value_61)
                            local_t2p_l781_c47e86511d_61 = value_61
                            _roots.scopes[-1].append(local_t2p_l781_c47e86511d_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_63 = local_t2p_l779_c8c1da2317_53.get()
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_65 = local_t2p_l769_9461ad846f_0.get()
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = _Cell(value_65)
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell("external")
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell(value_68)
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = _Cell("registry")
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                                            _stmt_stack[-1].append(value_71)
                                            local_t2p_l782_9fb05ece17_71 = value_71
                                            _roots.scopes[-1].append(local_t2p_l782_9fb05ece17_71)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_73 = local_t2p_l782_9fb05ece17_71
                                            value_74 = _Cell(value_73)
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = "get"
                                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = _Cell(value_76)
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                                            _stmt_stack[-1].append(value_78)
                                            local_t2p_l783_2669cbf378_78 = value_78
                                            _roots.scopes[-1].append(local_t2p_l783_2669cbf378_78)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_80 = local_t2p_l782_9fb05ece17_71
                                            value_81 = _Cell(value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = local_t2p_l783_2669cbf378_78
                                            value_83 = _Cell(value_82)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                                            _stmt_stack[-1].append(value_84)
                                            local_t2p_l784_c1f4f6aa18_84 = value_84
                                            _roots.scopes[-1].append(local_t2p_l784_c1f4f6aa18_84)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_86 = local_t2p_l784_c1f4f6aa18_84
                                        value_87 = _Cell(value_86)
                                        _stmt_stack[-1].append(value_87)
                                        value_88 = local_t2p_l782_9fb05ece17_71
                                        value_89 = _Cell(value_88)
                                        _stmt_stack[-1].append(value_89)
                                        value_90 = local_t2p_l783_2669cbf378_78
                                        value_91 = _Cell(value_90)
                                        _stmt_stack[-1].append(value_91)
                                        def value_92():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_93 = local_t2p_l774_f1bfee5ad1_5.get()
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = _Cell(value_93)
                                                    _stmt_stack[-1].append(value_94)
                                                    value_95 = 0.0
                                                    value_96 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_95,))
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = _Cell(value_96)
                                                    _stmt_stack[-1].append(value_97)
                                                    value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_94, value_97)
                                                    _stmt_stack[-1].append(value_98)
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = _roots.keep(_Vector([value_99], 1))
                                                    local_t2p_l785_e1d90031cb_100 = _roots.bind(_Cell(value_100))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_102 = _roots.keep(local_t2p_l785_e1d90031cb_100)
                                                value_103 = value_102
                                            return value_103
                                        value_104 = _roots.keep(value_92())
                                        value_105 = _Cell(value_104)
                                        _stmt_stack[-1].append(value_105)
                                        value_106 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_105)
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = value_106
                                    local_t2p_l786_6ad99cade3_107 = value_107
                                    _roots.scopes[-1].append(local_t2p_l786_6ad99cade3_107)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_109 = local_t2p_l786_6ad99cade3_107
                                value_110 = value_109.tag
                                value_111 = value_110 == 0
                                value_112 = value_111
                                if not value_111:
                                    value_113 = local_t2p_l786_6ad99cade3_107
                                    value_114 = value_113.tag
                                    value_115 = value_114 == 1
                                    value_112 = value_115
                                if value_112:
                                    value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_117)
                                    value_116 = value_117
                                else:
                                    value_118 = local_t2p_l786_6ad99cade3_107
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell("id")
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    value_116 = value_121
                                value_122 = _roots.keep(value_116)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_64, value_123)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_125 = local_t2p_l780_fbfd6948bc_57
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l769_9461ad846f_0.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell("external")
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell("uri")
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_131, value_132)
                                    _stmt_stack[-1].append(value_133)
                                    local_t2p_l787_046bc2e8f1_133 = value_133
                                    _roots.scopes[-1].append(local_t2p_l787_046bc2e8f1_133)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = local_t2p_l787_046bc2e8f1_133
                                value_136 = value_135.tag
                                value_137 = value_136 == 0
                                value_138 = value_137
                                if not value_137:
                                    value_139 = local_t2p_l787_046bc2e8f1_133
                                    value_140 = value_139.tag
                                    value_141 = value_140 == 1
                                    value_138 = value_141
                                if value_138:
                                    value_143 = _Cell("")
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell("(id) => id")
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = _Cell(False)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = _Cell(True)
                                    _stmt_stack[-1].append(value_147)
                                    def value_148():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_148()
                                        return _Function(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a, invoke, clone, state._function_code(unit_7a70858af028.fn____npm_cache_packages_e149b34141797f1bdf_287c3dcf1a), (state, ))
                                    value_149 = _roots.keep(value_148())
                                    value_150 = _Cell(value_149)
                                    _stmt_stack[-1].append(value_150)
                                    value_151 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_143, value_144, value_145, value_146, value_147, value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_142 = value_151
                                else:
                                    value_152 = local_t2p_l787_046bc2e8f1_133
                                    value_142 = value_152
                                value_153 = _roots.keep(value_142)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_126, value_154)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_156 = local_t2p_l779_c8c1da2317_53.get()
                            _stmt_stack[-1].append(value_156)
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_159)
                            if value_160:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_161 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_161)
                                            local_t2p_l788_cc7389185a_161 = value_161
                                            _roots.scopes[-1].append(local_t2p_l788_cc7389185a_161)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_163 = local_t2p_l788_cc7389185a_161
                                            value_164 = _Cell(value_163)
                                            _stmt_stack[-1].append(value_164)
                                            value_165 = _Cell("ref")
                                            _stmt_stack[-1].append(value_165)
                                            value_166 = local_t2p_l780_fbfd6948bc_57
                                            value_167 = _Cell(value_166)
                                            _stmt_stack[-1].append(value_167)
                                            value_168 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_167)
                                            _stmt_stack[-1].append(value_168)
                                            value_169 = _Cell(value_168)
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                            _stmt_stack[-1].append(value_170)
                                            value_171 = _Cell(value_170)
                                            _stmt_stack[-1].append(value_171)
                                            def value_172():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_173 = local_t2p_l779_c8c1da2317_53.get()
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _Cell(value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = _Cell(value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = _roots.keep(_Vector([value_176], 1))
                                                        local_t2p_l789_b9b5eeef75_177 = _roots.bind(_Cell(value_177))
                                                    value_179 = _roots.keep(local_t2p_l789_b9b5eeef75_177)
                                                    value_180 = value_179
                                                return value_180
                                            value_181 = _roots.keep(value_172())
                                            value_182 = _Cell(value_181)
                                            _stmt_stack[-1].append(value_182)
                                            value_183 = _Cell("uriGenerator")
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = _Cell(True)
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_169, value_171, value_182, value_183, value_184)
                                            _stmt_stack[-1].append(value_185)
                                            value_186 = _Cell(value_185)
                                            _stmt_stack[-1].append(value_186)
                                            value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_164, value_165, value_186)
                                        value_188 = local_t2p_l788_cc7389185a_161
                                        value_189 = value_188
                                    _roots.operands[0].append(value_189)
                                    return value_189
                            else:
                                pass
                        with _roots.heap.statement_context:
                            value_190 = local_t2p_l781_c47e86511d_61
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_192 = local_t2p_l774_f1bfee5ad1_5.get()
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = 1.0
                                    value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_194,))
                                    _stmt_stack[-1].append(value_195)
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_193, value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = _Cell(value_197)
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell("defId")
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_198, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    local_t2p_l790_c854a6275b_200 = _roots.bind(_Cell(value_200))
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_202 = True
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_202:
                                            break
                                        try:
                                            def value_203():
                                                with _roots.heap.statement_context:
                                                    value_204 = local_t2p_l790_c854a6275b_200.get()
                                                    _stmt_stack[-1].append(value_204)
                                                    value_205 = value_204.tag
                                                    value_206 = value_205 == 0
                                                    value_207 = value_206
                                                    if not value_206:
                                                        value_208 = local_t2p_l790_c854a6275b_200.get()
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = value_208.tag
                                                        value_210 = value_209 == 1
                                                        value_207 = value_210
                                                    if value_207:
                                                        with _roots.heap.statement_context:
                                                            value_211 = local_t2p_l774_f1bfee5ad1_5.get()
                                                            _stmt_stack[-1].append(value_211)
                                                            value_212 = _Cell(value_211)
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = 1.0
                                                            value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_213,))
                                                            _stmt_stack[-1].append(value_214)
                                                            value_215 = _Cell(value_214)
                                                            _stmt_stack[-1].append(value_215)
                                                            value_216 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_212, value_215)
                                                            _stmt_stack[-1].append(value_216)
                                                            value_217 = _Cell(value_216)
                                                            _stmt_stack[-1].append(value_217)
                                                            value_218 = _Cell("schema")
                                                            _stmt_stack[-1].append(value_218)
                                                            value_219 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_217, value_218)
                                                            _stmt_stack[-1].append(value_219)
                                                            value_220 = _Cell(value_219)
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = _Cell("id")
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_220, value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            local_t2p_l790_c854a6275b_200.value = value_222
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                with _roots.heap.statement_context:
                                                    value_223 = local_t2p_l790_c854a6275b_200.get()
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = value_223.tag
                                                    value_225 = value_224 == 0
                                                    value_226 = value_225
                                                    if not value_225:
                                                        value_227 = local_t2p_l790_c854a6275b_200.get()
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = value_227.tag
                                                        value_229 = value_228 == 1
                                                        value_226 = value_229
                                                    if value_226:
                                                        with _roots.heap.statement_context:
                                                            value_230 = "schema"
                                                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_233 = local_t2p_l769_9461ad846f_0.get()
                                                                    local_t2p_l791_77a3dcc44d_233 = value_233
                                                                    _roots.scopes[-1].append(local_t2p_l791_77a3dcc44d_233)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                try:
                                                                    value_235 = "counter"
                                                                    value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                                                                    local_t2p_l792_e80decd9ae_236 = value_236
                                                                    _roots.scopes[-1].append(local_t2p_l792_e80decd9ae_236)
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                with _roots.heap.statement_context:
                                                                    value_238 = local_t2p_l791_77a3dcc44d_233
                                                                    value_239 = _Cell(value_238)
                                                                    _stmt_stack[-1].append(value_239)
                                                                    value_240 = local_t2p_l792_e80decd9ae_236
                                                                    value_241 = _Cell(value_240)
                                                                    _stmt_stack[-1].append(value_241)
                                                                    value_242 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_239, value_241)
                                                                    _stmt_stack[-1].append(value_242)
                                                                    value_243 = _Cell(value_242)
                                                                    _stmt_stack[-1].append(value_243)
                                                                    value_244 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_243)
                                                                    _stmt_stack[-1].append(value_244)
                                                                    local_t2p_l793_344a959441_244 = value_244
                                                                    _roots.scopes[-1].append(local_t2p_l793_344a959441_244)
                                                                with _roots.heap.statement_context:
                                                                    value_246 = local_t2p_l793_344a959441_244
                                                                    value_247 = _Cell(value_246)
                                                                    _stmt_stack[-1].append(value_247)
                                                                    value_248 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_248)
                                                                    value_249 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_247, value_248)
                                                                    _stmt_stack[-1].append(value_249)
                                                                    local_t2p_l794_27b0d47a26_249 = value_249
                                                                    _roots.scopes[-1].append(local_t2p_l794_27b0d47a26_249)
                                                                with _roots.heap.statement_context:
                                                                    value_251 = local_t2p_l791_77a3dcc44d_233
                                                                    value_252 = _Cell(value_251)
                                                                    _stmt_stack[-1].append(value_252)
                                                                    value_253 = local_t2p_l792_e80decd9ae_236
                                                                    value_254 = _Cell(value_253)
                                                                    _stmt_stack[-1].append(value_254)
                                                                    value_255 = local_t2p_l794_27b0d47a26_249
                                                                    value_256 = _Cell(value_255)
                                                                    _stmt_stack[-1].append(value_256)
                                                                    value_257 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_257)
                                                                    value_258 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_252, value_254, value_256, value_257)
                                                                value_259 = local_t2p_l793_344a959441_244
                                                                value_260 = value_259
                                                            value_261 = _Cell(value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_261)
                                                            _stmt_stack[-1].append(value_262)
                                                            value_263 = _Cell(value_262)
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = ""
                                                            value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                                            _stmt_stack[-1].append(value_265)
                                                            value_266 = _Cell(value_265)
                                                            _stmt_stack[-1].append(value_266)
                                                            value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_263, value_266)
                                                            _stmt_stack[-1].append(value_267)
                                                            value_268 = _Cell(value_267)
                                                            _stmt_stack[-1].append(value_268)
                                                            value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_232, value_268)
                                                            _stmt_stack[-1].append(value_269)
                                                            local_t2p_l790_c854a6275b_200.value = value_269
                                                    else:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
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
                                            value_203()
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
                                value_270 = local_t2p_l790_c854a6275b_200.get()
                                _stmt_stack[-1].append(value_270)
                                value_271 = value_270
                            value_272 = _Cell(value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_191, value_272)
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_274 = local_t2p_l774_f1bfee5ad1_5.get()
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = _Cell(value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = 1.0
                                    value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_276,))
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell(value_277)
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_275, value_278)
                                    _stmt_stack[-1].append(value_279)
                                    local_t2p_l795_04ea3e215e_279 = value_279
                                    _roots.scopes[-1].append(local_t2p_l795_04ea3e215e_279)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_281 = "defId"
                                    value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                                    local_t2p_l796_5bc983b448_282 = value_282
                                    _roots.scopes[-1].append(local_t2p_l796_5bc983b448_282)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_284 = local_t2p_l781_c47e86511d_61
                                        value_285 = _Cell(value_284)
                                        _stmt_stack[-1].append(value_285)
                                        value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                        _stmt_stack[-1].append(value_286)
                                        local_t2p_l797_4bfa0013d6_286 = value_286
                                        _roots.scopes[-1].append(local_t2p_l797_4bfa0013d6_286)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_288 = local_t2p_l795_04ea3e215e_279
                                        value_289 = _Cell(value_288)
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = local_t2p_l796_5bc983b448_282
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = local_t2p_l797_4bfa0013d6_286
                                        value_293 = _Cell(value_292)
                                        _stmt_stack[-1].append(value_293)
                                        value_294 = _Cell(True)
                                        _stmt_stack[-1].append(value_294)
                                        value_295 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_289, value_291, value_293, value_294)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_296 = local_t2p_l797_4bfa0013d6_286
                                    value_297 = value_296
                                value_298 = _roots.keep(value_297)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_299 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_299)
                                    local_t2p_l798_4cfe301086_299 = value_299
                                    _roots.scopes[-1].append(local_t2p_l798_4cfe301086_299)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_301 = local_t2p_l798_4cfe301086_299
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell("defId")
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = local_t2p_l781_c47e86511d_61
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                    _stmt_stack[-1].append(value_306)
                                    value_307 = _Cell(value_306)
                                    _stmt_stack[-1].append(value_307)
                                    value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_302, value_303, value_307)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_309 = local_t2p_l798_4cfe301086_299
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = _Cell("ref")
                                    _stmt_stack[-1].append(value_311)
                                    value_312 = ""
                                    value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = _Cell(value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = local_t2p_l780_fbfd6948bc_57
                                    value_316 = _Cell(value_315)
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_316)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = _Cell(value_317)
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = _Cell(value_319)
                                    _stmt_stack[-1].append(value_320)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_321 = "__shared"
                                            value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                            value_323 = _Cell(value_322)
                                            value_324 = _Vector([value_323], 1)
                                            local_t2p_l799_63244c57b8_324 = _roots.bind(_Cell(value_324))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_326 = _roots.keep(local_t2p_l799_63244c57b8_324)
                                        value_327 = value_326
                                    value_328 = _Cell(value_327)
                                    _stmt_stack[-1].append(value_328)
                                    value_329 = _Cell("uriGenerator")
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell(True)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_318, value_320, value_328, value_329, value_330)
                                    _stmt_stack[-1].append(value_331)
                                    value_332 = _Cell(value_331)
                                    _stmt_stack[-1].append(value_332)
                                    value_333 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_332)
                                    _stmt_stack[-1].append(value_333)
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = "#/"
                                    value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = _Cell(value_336)
                                    _stmt_stack[-1].append(value_337)
                                    value_338 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_334, value_337)
                                    _stmt_stack[-1].append(value_338)
                                    value_339 = _Cell(value_338)
                                    _stmt_stack[-1].append(value_339)
                                    value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_314, value_339)
                                    _stmt_stack[-1].append(value_340)
                                    value_341 = _Cell(value_340)
                                    _stmt_stack[-1].append(value_341)
                                    value_342 = local_t2p_l775_706758f197_9
                                    value_343 = _Cell(value_342)
                                    _stmt_stack[-1].append(value_343)
                                    value_344 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_343)
                                    _stmt_stack[-1].append(value_344)
                                    value_345 = _Cell(value_344)
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = "/"
                                    value_349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_348,))
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _Cell(value_349)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_347, value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = _Cell(value_351)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5257")
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = _Cell("encodeJSONPointerSegment")
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell("function encodeJSONPointerSegment(segment) {\n    return segment.replace(/~/g, \"~0\").replace(/\\//g, \"~1\");\n}")
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = _Cell(True)
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _Cell(True)
                                    _stmt_stack[-1].append(value_358)
                                    def value_359():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_359()
                                        return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8), (state, ))
                                    value_360 = _roots.keep(value_359())
                                    value_361 = _Cell(value_360)
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_353, value_354, value_355, value_356, value_357, value_358, value_361)
                                    _stmt_stack[-1].append(value_362)
                                    value_363 = _Cell(value_362)
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_364)
                                    value_365 = _Cell(value_364)
                                    _stmt_stack[-1].append(value_365)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_366 = local_t2p_l781_c47e86511d_61
                                            value_367 = _Cell(value_366)
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_367)
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = _Cell(value_368)
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _roots.keep(_Vector([value_369], 1))
                                            local_t2p_l800_01416cdfca_370 = _roots.bind(_Cell(value_370))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_372 = _roots.keep(local_t2p_l800_01416cdfca_370)
                                        value_373 = value_372
                                    value_374 = _Cell(value_373)
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = _Cell("encodeJSONPointerSegment")
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = _Cell(True)
                                    _stmt_stack[-1].append(value_376)
                                    value_377 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_363, value_365, value_374, value_375, value_376)
                                    _stmt_stack[-1].append(value_377)
                                    value_378 = _Cell(value_377)
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_378)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = _Cell(value_379)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = ""
                                    value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                                    _stmt_stack[-1].append(value_382)
                                    value_383 = _Cell(value_382)
                                    _stmt_stack[-1].append(value_383)
                                    value_384 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_380, value_383)
                                    _stmt_stack[-1].append(value_384)
                                    value_385 = _Cell(value_384)
                                    _stmt_stack[-1].append(value_385)
                                    value_386 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_352, value_385)
                                    _stmt_stack[-1].append(value_386)
                                    value_387 = _Cell(value_386)
                                    _stmt_stack[-1].append(value_387)
                                    value_388 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_341, value_387)
                                    _stmt_stack[-1].append(value_388)
                                    value_389 = _Cell(value_388)
                                    _stmt_stack[-1].append(value_389)
                                    value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_310, value_311, value_389)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_391 = local_t2p_l798_4cfe301086_299
                                value_392 = value_391
                            _roots.operands[0].append(value_392)
                            return value_392
                        except (_Return, _Thrown) as _stmt_error:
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
                value_393 = local_t2p_l776_8a3d472d54_13
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = "#"
                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_395,))
                _stmt_stack[-1].append(value_396)
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                value_398 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_394, value_397)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_399 = local_t2p_l777_73013fae5a_17
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                value_401 = ""
                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_401,))
                _stmt_stack[-1].append(value_402)
                value_403 = _Cell(value_402)
                _stmt_stack[-1].append(value_403)
                value_404 = local_t2p_l776_8a3d472d54_13
                value_405 = _Cell(value_404)
                _stmt_stack[-1].append(value_405)
                value_406 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_405)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell(value_406)
                _stmt_stack[-1].append(value_407)
                value_408 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_407)
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell(value_408)
                _stmt_stack[-1].append(value_409)
                value_410 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_403, value_409)
                _stmt_stack[-1].append(value_410)
                value_411 = _Cell(value_410)
                _stmt_stack[-1].append(value_411)
                value_412 = "/"
                value_413 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_412,))
                _stmt_stack[-1].append(value_413)
                value_414 = _Cell(value_413)
                _stmt_stack[-1].append(value_414)
                value_415 = local_t2p_l775_706758f197_9
                value_416 = _Cell(value_415)
                _stmt_stack[-1].append(value_416)
                value_417 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_416)
                _stmt_stack[-1].append(value_417)
                value_418 = _Cell(value_417)
                _stmt_stack[-1].append(value_418)
                value_419 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_418)
                _stmt_stack[-1].append(value_419)
                value_420 = _Cell(value_419)
                _stmt_stack[-1].append(value_420)
                value_421 = "/"
                value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_421,))
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_420, value_423)
                _stmt_stack[-1].append(value_424)
                value_425 = _Cell(value_424)
                _stmt_stack[-1].append(value_425)
                value_426 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_414, value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = _Cell(value_426)
                _stmt_stack[-1].append(value_427)
                value_428 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_411, value_427)
                _stmt_stack[-1].append(value_428)
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                value_430 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_400, value_429)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_431 = local_t2p_l774_f1bfee5ad1_5.get()
                        _stmt_stack[-1].append(value_431)
                        value_432 = _Cell(value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = 1.0
                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_433,))
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_432, value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = local_t2p_l770_844ab64cac_1.get()
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_439)
                        _stmt_stack[-1].append(value_440)
                        value_441 = _Cell(value_440)
                        _stmt_stack[-1].append(value_441)
                        value_442 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_437, value_441)
                        value_443 = value_442
                        value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_443,))
                        _stmt_stack[-1].append(value_444)
                        local_t2p_l801_04995216b3_444 = value_444
                        _roots.scopes[-1].append(local_t2p_l801_04995216b3_444)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_446 = local_t2p_l801_04995216b3_444
                    value_447 = _Cell(value_446)
                    _stmt_stack[-1].append(value_447)
                    value_448 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_447)
                    if value_448:
                        value_450 = local_t2p_l774_f1bfee5ad1_5.get()
                        _stmt_stack[-1].append(value_450)
                        value_451 = _Cell(value_450)
                        _stmt_stack[-1].append(value_451)
                        value_452 = 1.0
                        value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_452,))
                        _stmt_stack[-1].append(value_453)
                        value_454 = _Cell(value_453)
                        _stmt_stack[-1].append(value_454)
                        value_455 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_451, value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell(value_455)
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell("schema")
                        _stmt_stack[-1].append(value_457)
                        value_458 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_456, value_457)
                        _stmt_stack[-1].append(value_458)
                        value_459 = _Cell(value_458)
                        _stmt_stack[-1].append(value_459)
                        value_460 = _Cell("id")
                        _stmt_stack[-1].append(value_460)
                        value_461 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_459, value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell(value_461)
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_462)
                        value_464 = not (value_463)
                        value_465 = value_464
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_465,))
                        _stmt_stack[-1].append(value_466)
                        value_449 = value_466
                    else:
                        value_467 = local_t2p_l801_04995216b3_444
                        value_449 = value_467
                    value_468 = _roots.keep(value_449)
                value_469 = _Cell(value_468)
                _stmt_stack[-1].append(value_469)
                value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_469)
                if value_470:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_471 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_471)
                                local_t2p_l802_ff0ab0d4d6_471 = value_471
                                _roots.scopes[-1].append(local_t2p_l802_ff0ab0d4d6_471)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_473 = local_t2p_l802_ff0ab0d4d6_471
                                value_474 = _Cell(value_473)
                                _stmt_stack[-1].append(value_474)
                                value_475 = _Cell("ref")
                                _stmt_stack[-1].append(value_475)
                                value_476 = local_t2p_l776_8a3d472d54_13
                                value_477 = _Cell(value_476)
                                _stmt_stack[-1].append(value_477)
                                value_478 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_477)
                                _stmt_stack[-1].append(value_478)
                                value_479 = _Cell(value_478)
                                _stmt_stack[-1].append(value_479)
                                value_480 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_474, value_475, value_479)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_481 = local_t2p_l802_ff0ab0d4d6_471
                            value_482 = value_481
                        _roots.operands[0].append(value_482)
                        return value_482
                    except (_Return, _Thrown) as _stmt_error:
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
                value_483 = local_t2p_l778_53aa33fb10_21
                value_484 = _Cell(value_483)
                _stmt_stack[-1].append(value_484)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_485 = local_t2p_l774_f1bfee5ad1_5.get()
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = 1.0
                        value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_487,))
                        _stmt_stack[-1].append(value_488)
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_486, value_489)
                        _stmt_stack[-1].append(value_490)
                        value_491 = _Cell(value_490)
                        _stmt_stack[-1].append(value_491)
                        value_492 = _Cell("schema")
                        _stmt_stack[-1].append(value_492)
                        value_493 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_491, value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = _Cell(value_493)
                        _stmt_stack[-1].append(value_494)
                        value_495 = _Cell("id")
                        _stmt_stack[-1].append(value_495)
                        value_496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_494, value_495)
                        _stmt_stack[-1].append(value_496)
                        local_t2p_l803_d977491218_496 = value_496
                        _roots.scopes[-1].append(local_t2p_l803_d977491218_496)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_498 = local_t2p_l803_d977491218_496
                    value_499 = value_498.tag
                    value_500 = value_499 == 0
                    value_501 = value_500
                    if not value_500:
                        value_502 = local_t2p_l803_d977491218_496
                        value_503 = value_502.tag
                        value_504 = value_503 == 1
                        value_501 = value_504
                    if value_501:
                        value_506 = "__schema"
                        value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_506,))
                        _stmt_stack[-1].append(value_507)
                        value_508 = _Cell(value_507)
                        _stmt_stack[-1].append(value_508)
                        with _roots.heap.scope_context:
                            try:
                                value_509 = local_t2p_l769_9461ad846f_0.get()
                                local_t2p_l804_35ac0914a3_509 = value_509
                                _roots.scopes[-1].append(local_t2p_l804_35ac0914a3_509)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_511 = "counter"
                                value_512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_511,))
                                local_t2p_l805_7b21692dbc_512 = value_512
                                _roots.scopes[-1].append(local_t2p_l805_7b21692dbc_512)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_514 = local_t2p_l804_35ac0914a3_509
                                value_515 = _Cell(value_514)
                                _stmt_stack[-1].append(value_515)
                                value_516 = local_t2p_l805_7b21692dbc_512
                                value_517 = _Cell(value_516)
                                _stmt_stack[-1].append(value_517)
                                value_518 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_515, value_517)
                                _stmt_stack[-1].append(value_518)
                                value_519 = _Cell(value_518)
                                _stmt_stack[-1].append(value_519)
                                value_520 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_519)
                                _stmt_stack[-1].append(value_520)
                                local_t2p_l806_16615175a1_520 = value_520
                                _roots.scopes[-1].append(local_t2p_l806_16615175a1_520)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_522 = local_t2p_l806_16615175a1_520
                                value_523 = _Cell(value_522)
                                _stmt_stack[-1].append(value_523)
                                value_524 = _Cell(1.0)
                                _stmt_stack[-1].append(value_524)
                                value_525 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_523, value_524)
                                _stmt_stack[-1].append(value_525)
                                local_t2p_l807_11a7516021_525 = value_525
                                _roots.scopes[-1].append(local_t2p_l807_11a7516021_525)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_527 = local_t2p_l804_35ac0914a3_509
                                value_528 = _Cell(value_527)
                                _stmt_stack[-1].append(value_528)
                                value_529 = local_t2p_l805_7b21692dbc_512
                                value_530 = _Cell(value_529)
                                _stmt_stack[-1].append(value_530)
                                value_531 = local_t2p_l807_11a7516021_525
                                value_532 = _Cell(value_531)
                                _stmt_stack[-1].append(value_532)
                                value_533 = _Cell(True)
                                _stmt_stack[-1].append(value_533)
                                value_534 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_528, value_530, value_532, value_533)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_535 = local_t2p_l806_16615175a1_520
                            value_536 = value_535
                        value_537 = _Cell(value_536)
                        _stmt_stack[-1].append(value_537)
                        value_538 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_537)
                        _stmt_stack[-1].append(value_538)
                        value_539 = _Cell(value_538)
                        _stmt_stack[-1].append(value_539)
                        value_540 = ""
                        value_541 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_540,))
                        _stmt_stack[-1].append(value_541)
                        value_542 = _Cell(value_541)
                        _stmt_stack[-1].append(value_542)
                        value_543 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_539, value_542)
                        _stmt_stack[-1].append(value_543)
                        value_544 = _Cell(value_543)
                        _stmt_stack[-1].append(value_544)
                        value_545 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_508, value_544)
                        _stmt_stack[-1].append(value_545)
                        value_505 = value_545
                    else:
                        value_546 = local_t2p_l803_d977491218_496
                        value_505 = value_546
                    value_547 = _roots.keep(value_505)
                value_548 = _Cell(value_547)
                _stmt_stack[-1].append(value_548)
                value_549 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_484, value_548)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_550 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_550)
                        local_t2p_l808_fcfd6368a8_550 = value_550
                        _roots.scopes[-1].append(local_t2p_l808_fcfd6368a8_550)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_552 = local_t2p_l808_fcfd6368a8_550
                        value_553 = _Cell(value_552)
                        _stmt_stack[-1].append(value_553)
                        value_554 = _Cell("defId")
                        _stmt_stack[-1].append(value_554)
                        value_555 = local_t2p_l778_53aa33fb10_21
                        value_556 = _Cell(value_555)
                        _stmt_stack[-1].append(value_556)
                        value_557 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_556)
                        _stmt_stack[-1].append(value_557)
                        value_558 = _Cell(value_557)
                        _stmt_stack[-1].append(value_558)
                        value_559 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_553, value_554, value_558)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_560 = local_t2p_l808_fcfd6368a8_550
                        value_561 = _Cell(value_560)
                        _stmt_stack[-1].append(value_561)
                        value_562 = _Cell("ref")
                        _stmt_stack[-1].append(value_562)
                        value_563 = local_t2p_l777_73013fae5a_17
                        value_564 = _Cell(value_563)
                        _stmt_stack[-1].append(value_564)
                        value_565 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_564)
                        _stmt_stack[-1].append(value_565)
                        value_566 = _Cell(value_565)
                        _stmt_stack[-1].append(value_566)
                        value_567 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5257")
                        _stmt_stack[-1].append(value_567)
                        value_568 = _Cell("encodeJSONPointerSegment")
                        _stmt_stack[-1].append(value_568)
                        value_569 = _Cell(1.0)
                        _stmt_stack[-1].append(value_569)
                        value_570 = _Cell("function encodeJSONPointerSegment(segment) {\n    return segment.replace(/~/g, \"~0\").replace(/\\//g, \"~1\");\n}")
                        _stmt_stack[-1].append(value_570)
                        value_571 = _Cell(True)
                        _stmt_stack[-1].append(value_571)
                        value_572 = _Cell(True)
                        _stmt_stack[-1].append(value_572)
                        def value_573():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_573()
                            return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_e8c99d21a8), (state, ))
                        value_574 = _roots.keep(value_573())
                        value_575 = _Cell(value_574)
                        _stmt_stack[-1].append(value_575)
                        value_576 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_567, value_568, value_569, value_570, value_571, value_572, value_575)
                        _stmt_stack[-1].append(value_576)
                        value_577 = _Cell(value_576)
                        _stmt_stack[-1].append(value_577)
                        value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_578)
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_580 = local_t2p_l778_53aa33fb10_21
                                value_581 = _Cell(value_580)
                                _stmt_stack[-1].append(value_581)
                                value_582 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_581)
                                _stmt_stack[-1].append(value_582)
                                value_583 = _Cell(value_582)
                                _stmt_stack[-1].append(value_583)
                                value_584 = _roots.keep(_Vector([value_583], 1))
                                local_t2p_l809_89e6ac0d34_584 = _roots.bind(_Cell(value_584))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_586 = _roots.keep(local_t2p_l809_89e6ac0d34_584)
                            value_587 = value_586
                        value_588 = _Cell(value_587)
                        _stmt_stack[-1].append(value_588)
                        value_589 = _Cell("encodeJSONPointerSegment")
                        _stmt_stack[-1].append(value_589)
                        value_590 = _Cell(True)
                        _stmt_stack[-1].append(value_590)
                        value_591 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_577, value_579, value_588, value_589, value_590)
                        _stmt_stack[-1].append(value_591)
                        value_592 = _Cell(value_591)
                        _stmt_stack[-1].append(value_592)
                        value_593 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_566, value_592)
                        _stmt_stack[-1].append(value_593)
                        value_594 = _Cell(value_593)
                        _stmt_stack[-1].append(value_594)
                        value_595 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_561, value_562, value_594)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_596 = local_t2p_l808_fcfd6368a8_550
                    value_597 = value_596
                _roots.operands[0].append(value_597)
                return value_597
            except (_Return, _Thrown) as _stmt_error:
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
                value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_598)
                return value_598
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522(state, local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3, local_t2p_l1087_3316335c97_4, local_t2p_l1088_6ec90a5108_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522, unit_232313f05355, unit_3d0c4d3b503e, unit_42743286b416, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_b4498f1e517c, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_d as unit_42743286b416
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf7776b522 = True
    with state._heap.frame(state, (local_t2p_l1083_5432959034_0, local_t2p_l1084_e30b5e190e_1, local_t2p_l1085_1218bcd9c5_2, local_t2p_l1086_57a3be4a1d_3, local_t2p_l1087_3316335c97_4, local_t2p_l1088_6ec90a5108_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("ctx")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l1089_a8052eb324_9 = value_9
                _roots.scopes[-1].append(local_t2p_l1089_a8052eb324_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l1089_a8052eb324_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:771")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(1.0)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("function initializeContext(params) {\n    // Normalize target: convert old non-hyphenated versions to hyphenated versions\n    let target = params?.target ?? \"draft-2020-12\";\n    if (target === \"draft-4\")\n        target = \"draft-04\";\n    if (target === \"draft-7\")\n        target = \"draft-07\";\n    return {\n        processors: params.processors ?? {},\n        metadataRegistry: params?.metadata ?? globalRegistry,\n        target,\n        unrepresentable: params?.unrepresentable ?? \"throw\",\n        override: params?.override ?? (() => { }),\n        io: params?.io ?? \"output\",\n        counter: 0,\n        seen: new Map(),\n        sharedDefsExtractedFor: undefined,\n        sharedEmitDoneFor: undefined,\n        cycles: params?.cycles ?? \"ref\",\n        reused: params?.reused ?? \"inline\",\n        intersections: [],\n        deferred: [],\n        external: params?.external ?? undefined,\n    };\n}")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(True)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_19()
                    return _Function(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980, invoke, clone, state._function_code(unit_42743286b416.fn____npm_cache_packages_e149b34141797f1bdf_7e7a960980), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_13, value_14, value_15, value_16, value_17, value_18, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_26)
                                local_t2p_l1090_04032e6ced_26 = value_26
                                _roots.scopes[-1].append(local_t2p_l1090_04032e6ced_26)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_28 = local_t2p_l1090_04032e6ced_26
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = local_t2p_l1088_6ec90a5108_5.get()
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_29, value_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l1090_04032e6ced_26
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("processors")
                                _stmt_stack[-1].append(value_35)
                                value_36 = local_t2p_l1084_e30b5e190e_1.get()
                                _stmt_stack[-1].append(value_36)
                                value_37 = _Cell(value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = local_t2p_l1090_04032e6ced_26
                            value_40 = value_39
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = _roots.keep(_Vector([value_41], 1))
                        local_t2p_l1091_b2f5ec971b_42 = _roots.bind(_Cell(value_42))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = _roots.keep(local_t2p_l1091_b2f5ec971b_42)
                    value_45 = value_44
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("initializeContext")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_23, value_25, value_46, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:2563")
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("processSchema")
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(2.0)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("function processSchema(schema, ctx, _params = { path: [], schemaPath: [] }) {\n    var _a;\n    const def = schema._zod.def;\n    // check for schema in seens\n    const seen = ctx.seen.get(schema);\n    if (seen) {\n        seen.count++;\n        // check if cycle\n        const isCycle = _params.schemaPath.includes(schema);\n        if (isCycle) {\n            seen.cycle = _params.path;\n        }\n        return seen.schema;\n    }\n    // initialize\n    const result = { schema: {}, count: 1, cycle: undefined, path: _params.path };\n    ctx.seen.set(schema, result);\n    ctx.sharedDefsExtractedFor = undefined;\n    ctx.sharedEmitDoneFor = undefined;\n    // custom method overrides default behavior\n    const overrideSchema = schema._zod.toJSONSchema?.();\n    if (overrideSchema) {\n        result.schema = overrideSchema;\n    }\n    else {\n        const params = {\n            ..._params,\n            schemaPath: [..._params.schemaPath, schema],\n            path: _params.path,\n        };\n        if (schema._zod.processJSONSchema) {\n            schema._zod.processJSONSchema(ctx, result.schema, params);\n        }\n        else {\n            const _json = result.schema;\n            const processor = ctx.processors[def.type];\n            if (!processor) {\n                throw new Error(`[toJSONSchema]: Non-representable type encountered: ${def.type}`);\n            }\n            processor(schema, ctx, _json, params);\n        }\n        const parent = schema._zod.parent;\n        if (parent) {\n            // Also set ref if processor didn't (for inheritance)\n            if (!result.ref)\n                result.ref = parent;\n            processSchema(parent, ctx, params);\n            ctx.seen.get(parent).isParent = true;\n        }\n    }\n    // metadata\n    const meta = ctx.metadataRegistry.get(schema);\n    if (meta)\n        assignProps(result.schema, meta);\n    if (ctx.io === \"input\" && isTransforming(schema)) {\n        // examples/defaults only apply to output type of pipe\n        delete result.schema.examples;\n        delete result.schema.default;\n    }\n    // set prefault as default\n    if (ctx.io === \"input\" && \"_prefault\" in result.schema)\n        (_a = result.schema).default ?? (_a.default = result.schema._prefault);\n    delete result.schema._prefault;\n    // pulling fresh from ctx.seen in case it was overwritten\n    const _result = ctx.seen.get(schema);\n    return _result.schema;\n}")
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(True)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(True)
                _stmt_stack[-1].append(value_57)
                def value_58():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_58()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1647acdb9f), (state, ))
                value_59 = _roots.keep(value_58())
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_52, value_53, value_54, value_55, value_56, value_57, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l1083_5432959034_0.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = local_t2p_l1089_a8052eb324_9
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _roots.keep(_Vector([value_66, value_70], 2))
                        local_t2p_l1092_b1d9b8ff39_71 = _roots.bind(_Cell(value_71))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = _roots.keep(local_t2p_l1092_b1d9b8ff39_71)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("processSchema")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(True)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_62, value_64, value_75, value_76, value_77)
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
            _stmt_stack.append([])
            try:
                value_79 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5372")
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(2.0)
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell("function extractDefs(ctx, schema\n// params: EmitParams\n) {\n    // iterate over seen map;\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // With `external` set, every registered schema resolves through the external branch of `makeURI`, so the root branch below produces the same ref the external branch would — this pass is identical whichever schema it is called with, and only needs to run once.\n    if (ctx.external && ctx.sharedDefsExtractedFor === ctx.external)\n        return;\n    // Track ids to detect duplicates across different schemas\n    const idToSchema = new Map();\n    for (const entry of ctx.seen.entries()) {\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            const existing = idToSchema.get(id);\n            if (existing && existing !== entry[0]) {\n                throw new Error(`Duplicate schema id \"${id}\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together.`);\n            }\n            idToSchema.set(id, entry[0]);\n        }\n    }\n    // returns a ref to the schema defId will be empty if the ref points to an external schema (or #)\n    const makeURI = (entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    };\n    // stored cached version in `def` property remove all properties, set $ref\n    const extractToDef = (entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    };\n    // throw on cycles\n    // break cycles\n    if (ctx.cycles === \"throw\") {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.cycle) {\n                throw new Error(\"Cycle detected: \" +\n                    `#/${seen.cycle?.join(\"/\")}/<root>` +\n                    '\\n\\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs.');\n            }\n        }\n    }\n    // extract schemas into $defs\n    for (const entry of ctx.seen.entries()) {\n        const seen = entry[1];\n        // convert root schema to # $ref\n        if (schema === entry[0]) {\n            extractToDef(entry); // this has special handling for the root schema\n            continue;\n        }\n        // extract schemas that are in the external registry\n        if (ctx.external) {\n            const ext = ctx.external.registry.get(entry[0])?.id;\n            if (schema !== entry[0] && ext) {\n                extractToDef(entry);\n                continue;\n            }\n        }\n        // extract schemas with `id` meta\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            extractToDef(entry);\n            continue;\n        }\n        // break cycles\n        if (seen.cycle) {\n            // any\n            extractToDef(entry);\n            continue;\n        }\n        // extract reused schemas\n        if (seen.count > 1) {\n            if (ctx.reused === \"ref\") {\n                extractToDef(entry);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedDefsExtractedFor = ctx.external;\n}")
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(True)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(True)
                _stmt_stack[-1].append(value_84)
                def value_85():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_85()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c), (state, ))
                value_86 = _roots.keep(value_85())
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_79, value_80, value_81, value_82, value_83, value_84, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l1089_a8052eb324_9
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = local_t2p_l1083_5432959034_0.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _roots.keep(_Vector([value_95, value_97], 2))
                        local_t2p_l1093_c475a4fb51_98 = _roots.bind(_Cell(value_98))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_100 = _roots.keep(local_t2p_l1093_c475a4fb51_98)
                    value_101 = value_100
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(True)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_89, value_91, value_102, value_103, value_104)
                _stmt_stack[-1].append(value_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_106 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:18011")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("finalize")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(2.0)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("function finalize(ctx, schema) {\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // flatten refs - inherit properties from parent schemas\n    const flattenRef = (zodSchema) => {\n        const seen = ctx.seen.get(zodSchema);\n        // already processed\n        if (seen.ref === null)\n            return;\n        const schema = seen.def ?? seen.schema;\n        const _cached = { ...schema };\n        const ref = seen.ref;\n        seen.ref = null; // prevent infinite recursion\n        if (ref) {\n            flattenRef(ref);\n            const refSeen = ctx.seen.get(ref);\n            const refSchema = refSeen.schema;\n            // merge referenced schema into current\n            if (refSchema.$ref && (ctx.target === \"draft-07\" || ctx.target === \"draft-04\" || ctx.target === \"openapi-3.0\")) {\n                // older drafts can't combine $ref with other properties\n                schema.allOf = schema.allOf ?? [];\n                schema.allOf.push(refSchema);\n            }\n            else {\n                assignProps(schema, refSchema);\n            }\n            // restore child's own properties (child wins)\n            assignProps(schema, _cached);\n            const isParentRef = zodSchema._zod.parent === ref;\n            // For parent chain, child is a refinement - remove parent-only properties\n            if (isParentRef) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (!(key in _cached)) {\n                        delete schema[key];\n                    }\n                }\n            }\n            // When ref was extracted to $defs, remove properties that match the definition\n            if (refSchema.$ref && refSeen.def) {\n                for (const key in schema) {\n                    if (key === \"$ref\" || key === \"allOf\")\n                        continue;\n                    if (key in refSeen.def && JSON.stringify(schema[key]) === JSON.stringify(refSeen.def[key])) {\n                        delete schema[key];\n                    }\n                }\n            }\n        }\n        // If parent was extracted (has $ref), propagate $ref to this schema. This handles cases like: readonly().meta({id}).describe() where processor sets ref to innerType but parent should be referenced\n        const parent = zodSchema._zod.parent;\n        if (parent && parent !== ref) {\n            // Ensure parent is processed first so its def has inherited properties\n            flattenRef(parent);\n            const parentSeen = ctx.seen.get(parent);\n            if (parentSeen?.schema.$ref) {\n                schema.$ref = parentSeen.schema.$ref;\n                // De-duplicate with parent's definition\n                if (parentSeen.def) {\n                    for (const key in schema) {\n                        if (key === \"$ref\" || key === \"allOf\")\n                            continue;\n                        if (key in parentSeen.def && JSON.stringify(schema[key]) === JSON.stringify(parentSeen.def[key])) {\n                            delete schema[key];\n                        }\n                    }\n                }\n            }\n        }\n        // execute overrides\n        ctx.override({\n            zodSchema: zodSchema,\n            jsonSchema: schema,\n            path: seen.path ?? [],\n        });\n    };\n    // Flattening walks the whole map and clears each `ref` as it goes, so a second call over the same map is a no-op scan. Skip it outright once it has run for a registry conversion.\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of [...ctx.seen.entries()].reverse()) {\n            flattenRef(entry[0]);\n        }\n        if (ctx.target !== \"openapi-3.0\") {\n            for (const entry of ctx.seen.entries()) {\n                compactTypeUnion(entry[1].def ?? entry[1].schema);\n            }\n        }\n        for (const rewrite of ctx.deferred)\n            rewrite();\n        // After flattening, every member that was extracted is a `$ref`, so the fold sees the final shape. A schema that inherits an intersection — through `z.lazy`, or any `ref` chain — holds the same `allOf` array, so fold by array identity to catch every copy.\n        if (ctx.intersections.length) {\n            const carriers = new Map();\n            for (const seen of ctx.seen.values()) {\n                for (const json of [seen.schema, seen.def]) {\n                    const allOf = json?.allOf;\n                    if (!Array.isArray(allOf))\n                        continue;\n                    const existing = carriers.get(allOf);\n                    if (existing)\n                        existing.push(json);\n                    else\n                        carriers.set(allOf, [json]);\n                }\n            }\n            for (const allOf of ctx.intersections) {\n                for (const json of carriers.get(allOf) ?? [])\n                    foldIntersection(json);\n            }\n        }\n    }\n    const result = {};\n    if (ctx.target === \"draft-2020-12\") {\n        result.$schema = \"https://json-schema.org/draft/2020-12/schema\";\n    }\n    else if (ctx.target === \"draft-07\") {\n        result.$schema = \"http://json-schema.org/draft-07/schema#\";\n    }\n    else if (ctx.target === \"draft-04\") {\n        result.$schema = \"http://json-schema.org/draft-04/schema#\";\n    }\n    else if (ctx.target === \"openapi-3.0\") {\n        // OpenAPI 3.0 schema objects should not include a $schema property\n    }\n    else {\n        // Arbitrary string values are allowed but won't have a $schema property set\n    }\n    if (ctx.external?.uri) {\n        const id = ctx.external.registry.get(schema)?.id;\n        if (!id)\n            throw new Error(\"Schema is missing an `id` property\");\n        result.$id = ctx.external.uri(id);\n    }\n    // when the root was extracted into $defs, `root.schema` is the `$ref` wrapper and `root.def` is the body that now lives under $defs\n    assignProps(result, root.defId ? root.schema : (root.def ?? root.schema));\n    // The `id` in `.meta()` is a Zod-specific registration tag used to extract schemas into $defs — it is not user-facing JSON Schema metadata. Strip it from the output body where it would otherwise leak. The id is preserved implicitly via the $defs key (and via $ref paths).\n    const rootMetaId = ctx.metadataRegistry.get(schema)?.id;\n    if (rootMetaId !== undefined && result.id === rootMetaId)\n        delete result.id;\n    // build defs object. With `external`, `defs` is the shared object every schema writes into, so the same entries are reassigned on every call. Without it, `defs` is fresh per call and must be rebuilt.\n    const defs = ctx.external?.defs ?? {};\n    if (!ctx.external || ctx.sharedEmitDoneFor !== ctx.external) {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.def && seen.defId) {\n                if (seen.def.id === seen.defId)\n                    delete seen.def.id;\n                assignProp(defs, seen.defId, seen.def);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedEmitDoneFor = ctx.external;\n    // set definitions in result\n    if (ctx.external) {\n    }\n    else {\n        if (Object.keys(defs).length > 0) {\n            if (ctx.target === \"draft-2020-12\") {\n                result.$defs = defs;\n            }\n            else {\n                result.definitions = defs;\n            }\n        }\n    }\n    try {\n        // this \"finalizes\" this schema and ensures all cycles are removed each call to finalize() is functionally independent though the seen map is shared\n        const finalized = JSON.parse(JSON.stringify(result));\n        Object.defineProperty(finalized, \"~standard\", {\n            value: {\n                ...schema[\"~standard\"],\n                jsonSchema: {\n                    input: createStandardJSONSchemaMethod(schema, \"input\", ctx.processors),\n                    output: createStandardJSONSchemaMethod(schema, \"output\", ctx.processors),\n                },\n            },\n            enumerable: false,\n            writable: false,\n        });\n        return finalized;\n    }\n    catch (_err) {\n        throw new Error(\"Error converting schema to JSON.\");\n    }\n}")
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(True)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                def value_112():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_112()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_ffcf3a26fc), (state, ))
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
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_119 = local_t2p_l1089_a8052eb324_9
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = local_t2p_l1083_5432959034_0.get()
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _roots.keep(_Vector([value_122, value_124], 2))
                        local_t2p_l1094_94c0690383_125 = _roots.bind(_Cell(value_125))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_127 = _roots.keep(local_t2p_l1094_94c0690383_125)
                    value_128 = value_127
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell("finalize")
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(True)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_116, value_118, value_129, value_130, value_131)
                _stmt_stack[-1].append(value_132)
                _roots.operands[0].append(value_132)
                return value_132
            except (_Return, _Thrown) as _stmt_error:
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
                value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_133)
                return value_133
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc, unit_8bbb157562b1, unit_b4498f1e517c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_7 as unit_b4498f1e517c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd525382fc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:5372")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("extractDefs")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function extractDefs(ctx, schema\n// params: EmitParams\n) {\n    // iterate over seen map;\n    const root = ctx.seen.get(schema);\n    if (!root)\n        throw new Error(\"Unprocessed schema. This is a bug in Zod.\");\n    // With `external` set, every registered schema resolves through the external branch of `makeURI`, so the root branch below produces the same ref the external branch would — this pass is identical whichever schema it is called with, and only needs to run once.\n    if (ctx.external && ctx.sharedDefsExtractedFor === ctx.external)\n        return;\n    // Track ids to detect duplicates across different schemas\n    const idToSchema = new Map();\n    for (const entry of ctx.seen.entries()) {\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            const existing = idToSchema.get(id);\n            if (existing && existing !== entry[0]) {\n                throw new Error(`Duplicate schema id \"${id}\" detected during JSON Schema conversion. Two different schemas cannot share the same id when converted together.`);\n            }\n            idToSchema.set(id, entry[0]);\n        }\n    }\n    // returns a ref to the schema defId will be empty if the ref points to an external schema (or #)\n    const makeURI = (entry) => {\n        // comparing the seen objects because sometimes multiple schemas map to the same seen object. e.g. lazy\n        // external is configured\n        const defsSegment = ctx.target === \"draft-2020-12\" ? \"$defs\" : \"definitions\";\n        if (ctx.external) {\n            const externalId = ctx.external.registry.get(entry[0])?.id; // ?? \"__shared\";// `__schema${ctx.counter++}`;\n            // check if schema is in the external registry\n            const uriGenerator = ctx.external.uri ?? ((id) => id);\n            if (externalId) {\n                return { ref: uriGenerator(externalId) };\n            }\n            // otherwise, add to __shared\n            const id = entry[1].defId ?? entry[1].schema.id ?? `schema${ctx.counter++}`;\n            entry[1].defId = id; // set defId so it will be reused if needed\n            return { defId: id, ref: `${uriGenerator(\"__shared\")}#/${defsSegment}/${encodeJSONPointerSegment(id)}` };\n        }\n        const uriPrefix = `#`;\n        const defUriPrefix = `${uriPrefix}/${defsSegment}/`;\n        // an id-less root has nowhere to be extracted to, so it stays inline and self-references as `#`\n        if (entry[1] === root && !entry[1].schema.id) {\n            return { ref: uriPrefix };\n        }\n        // self-contained schema\n        const defId = entry[1].schema.id ?? `__schema${ctx.counter++}`;\n        return { defId, ref: defUriPrefix + encodeJSONPointerSegment(defId) };\n    };\n    // stored cached version in `def` property remove all properties, set $ref\n    const extractToDef = (entry) => {\n        // if the schema is already a reference, do not extract it\n        if (entry[1].schema.$ref) {\n            return;\n        }\n        const seen = entry[1];\n        const { ref, defId } = makeURI(entry);\n        seen.def = { ...seen.schema };\n        // defId won't be set if the schema is a reference to an external schema or if the schema is the root schema\n        if (defId)\n            seen.defId = defId;\n        // wipe away all properties except $ref\n        const schema = seen.schema;\n        for (const key in schema) {\n            delete schema[key];\n        }\n        schema.$ref = ref;\n    };\n    // throw on cycles\n    // break cycles\n    if (ctx.cycles === \"throw\") {\n        for (const entry of ctx.seen.entries()) {\n            const seen = entry[1];\n            if (seen.cycle) {\n                throw new Error(\"Cycle detected: \" +\n                    `#/${seen.cycle?.join(\"/\")}/<root>` +\n                    '\\n\\nSet the `cycles` parameter to `\"ref\"` to resolve cyclical schemas with defs.');\n            }\n        }\n    }\n    // extract schemas into $defs\n    for (const entry of ctx.seen.entries()) {\n        const seen = entry[1];\n        // convert root schema to # $ref\n        if (schema === entry[0]) {\n            extractToDef(entry); // this has special handling for the root schema\n            continue;\n        }\n        // extract schemas that are in the external registry\n        if (ctx.external) {\n            const ext = ctx.external.registry.get(entry[0])?.id;\n            if (schema !== entry[0] && ext) {\n                extractToDef(entry);\n                continue;\n            }\n        }\n        // extract schemas with `id` meta\n        const id = ctx.metadataRegistry.get(entry[0])?.id;\n        if (id) {\n            extractToDef(entry);\n            continue;\n        }\n        // break cycles\n        if (seen.cycle) {\n            // any\n            extractToDef(entry);\n            continue;\n        }\n        // extract reused schemas\n        if (seen.count > 1) {\n            if (ctx.reused === \"ref\") {\n                extractToDef(entry);\n            }\n        }\n    }\n    if (ctx.external)\n        ctx.sharedDefsExtractedFor = ctx.external;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c, invoke, clone, state._function_code(unit_b4498f1e517c.fn____npm_cache_packages_e149b34141797f1bdf_cd2a48672c), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d = False
def fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d, unit_1cd8e40752bf
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2fe9f90d0d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9fe5025e50.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))
