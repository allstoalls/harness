# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f = False
def fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f(state, local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f, unit_0ff292b212bb, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_d7b99a5941fd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6cc22ae92f = True
    with state._heap.frame(state, (local_t2p_l165_e9f40e69ab_0, local_t2p_l166_17780fbaaa_1, local_t2p_l167_539316a31d_2, local_t2p_l168_b0cb593167_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("bySchema")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l169_cfb1510321_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("rewrites")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l170_ee05324780_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l169_cfb1510321_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("Map")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = _Vector([], 0)
                        local_t2p_l171_a234491217_19 = _roots.bind(_Cell(value_19))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = _roots.keep(local_t2p_l171_a234491217_19)
                    value_22 = value_21
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l168_b0cb593167_3.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("seen")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l172_329f1406cf_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l172_329f1406cf_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l172_329f1406cf_30
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = "values"
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l173_06567c6827_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l173_06567c6827_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l172_329f1406cf_30
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l173_06567c6827_37
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l174_40543aba3e_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l174_40543aba3e_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_45 = local_t2p_l174_40543aba3e_43
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l172_329f1406cf_30
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l173_06567c6827_37
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            with _roots.heap.scope_context:
                                try:
                                    value_51 = _Vector([], 0)
                                    local_t2p_l175_9a4619eb6b_51 = _roots.bind(_Cell(value_51))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_53 = _roots.keep(local_t2p_l175_9a4619eb6b_51)
                                value_54 = value_53
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = value_56
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l176_e12fe5541c_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l176_e12fe5541c_59.get()
                        _stmt_stack[-1].append(value_61)
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(0.0)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_62, value_63)
                        local_t2p_l177_6943ff4e80_64 = value_64
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_66 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_68 = local_t2p_l177_6943ff4e80_64
                                            value_69 = value_68 >= 0.0
                                            value_70 = value_69
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_70:
                                            break
                                        try:
                                            def value_71():
                                                nonlocal local_t2p_l177_6943ff4e80_64
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_72 = local_t2p_l176_e12fe5541c_59.get()
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell(value_72)
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = local_t2p_l177_6943ff4e80_64
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_73, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        local_t2p_l178_3fae759af4_76 = value_76
                                                        _roots.scopes[-1].append(local_t2p_l178_3fae759af4_76)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_78 = local_t2p_l178_3fae759af4_76
                                                                value_79 = _Cell(value_78)
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = _Cell("def")
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_79, value_80)
                                                                _stmt_stack[-1].append(value_81)
                                                                local_t2p_l179_3f91bb9e57_81 = value_81
                                                                _roots.scopes[-1].append(local_t2p_l179_3f91bb9e57_81)
                                                            value_83 = local_t2p_l179_3f91bb9e57_81
                                                            value_84 = _Cell(value_83)
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                                                            if value_85:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_87 = local_t2p_l169_cfb1510321_7.get()
                                                                        _stmt_stack[-1].append(value_87)
                                                                        value_88 = _Cell(value_87)
                                                                        _stmt_stack[-1].append(value_88)
                                                                        value_89 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_88)
                                                                        _stmt_stack[-1].append(value_89)
                                                                        local_t2p_l180_1b5db7117d_89 = value_89
                                                                        _roots.scopes[-1].append(local_t2p_l180_1b5db7117d_89)
                                                                    with _roots.heap.statement_context:
                                                                        value_91 = local_t2p_l180_1b5db7117d_89
                                                                        value_92 = _Cell(value_91)
                                                                        _stmt_stack[-1].append(value_92)
                                                                        value_93 = "has"
                                                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                                        _stmt_stack[-1].append(value_94)
                                                                        value_95 = _Cell(value_94)
                                                                        _stmt_stack[-1].append(value_95)
                                                                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                                                                        _stmt_stack[-1].append(value_96)
                                                                        local_t2p_l181_d33c509333_96 = value_96
                                                                        _roots.scopes[-1].append(local_t2p_l181_d33c509333_96)
                                                                    with _roots.heap.statement_context:
                                                                        value_98 = local_t2p_l180_1b5db7117d_89
                                                                        value_99 = _Cell(value_98)
                                                                        _stmt_stack[-1].append(value_99)
                                                                        value_100 = local_t2p_l181_d33c509333_96
                                                                        value_101 = _Cell(value_100)
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                                                                        _stmt_stack[-1].append(value_102)
                                                                        local_t2p_l182_cadb927072_102 = value_102
                                                                        _roots.scopes[-1].append(local_t2p_l182_cadb927072_102)
                                                                    value_104 = local_t2p_l182_cadb927072_102
                                                                    value_105 = _Cell(value_104)
                                                                    _stmt_stack[-1].append(value_105)
                                                                    value_106 = local_t2p_l180_1b5db7117d_89
                                                                    value_107 = _Cell(value_106)
                                                                    _stmt_stack[-1].append(value_107)
                                                                    value_108 = local_t2p_l181_d33c509333_96
                                                                    value_109 = _Cell(value_108)
                                                                    _stmt_stack[-1].append(value_109)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_110 = local_t2p_l178_3fae759af4_76
                                                                            value_111 = _Cell(value_110)
                                                                            _stmt_stack[-1].append(value_111)
                                                                            value_112 = _Cell("schema")
                                                                            _stmt_stack[-1].append(value_112)
                                                                            value_113 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_111, value_112)
                                                                            _stmt_stack[-1].append(value_113)
                                                                            value_114 = _Cell(value_113)
                                                                            _stmt_stack[-1].append(value_114)
                                                                            value_115 = _roots.keep(_Vector([value_114], 1))
                                                                            local_t2p_l183_c8ce4b4dfb_115 = _roots.bind(_Cell(value_115))
                                                                        value_117 = _roots.keep(local_t2p_l183_c8ce4b4dfb_115)
                                                                        value_118 = value_117
                                                                    value_119 = _Cell(value_118)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    value_120 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_119)
                                                                    _stmt_stack[-1].append(value_120)
                                                                    value_121 = value_120
                                                                value_122 = _Cell(value_121)
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_122)
                                                                value_124 = not (value_123)
                                                                value_125 = value_124
                                                                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_125,))
                                                                _stmt_stack[-1].append(value_126)
                                                                value_86 = value_126
                                                            else:
                                                                value_127 = local_t2p_l179_3f91bb9e57_81
                                                                value_86 = value_127
                                                            value_128 = _roots.keep(value_86)
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_129)
                                                        if value_130:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_131 = local_t2p_l169_cfb1510321_7.get()
                                                                        _stmt_stack[-1].append(value_131)
                                                                        value_132 = _Cell(value_131)
                                                                        _stmt_stack[-1].append(value_132)
                                                                        value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                                                                        _stmt_stack[-1].append(value_133)
                                                                        local_t2p_l184_b59a86a168_133 = value_133
                                                                        _roots.scopes[-1].append(local_t2p_l184_b59a86a168_133)
                                                                    with _roots.heap.statement_context:
                                                                        value_135 = local_t2p_l184_b59a86a168_133
                                                                        value_136 = _Cell(value_135)
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = "set"
                                                                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(value_138)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_136, value_139)
                                                                        _stmt_stack[-1].append(value_140)
                                                                        local_t2p_l185_cf50a3ed13_140 = value_140
                                                                        _roots.scopes[-1].append(local_t2p_l185_cf50a3ed13_140)
                                                                    with _roots.heap.statement_context:
                                                                        value_142 = local_t2p_l184_b59a86a168_133
                                                                        value_143 = _Cell(value_142)
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = local_t2p_l185_cf50a3ed13_140
                                                                        value_145 = _Cell(value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                        value_146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_143, value_145)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        local_t2p_l186_9ff616a9ae_146 = value_146
                                                                        _roots.scopes[-1].append(local_t2p_l186_9ff616a9ae_146)
                                                                    value_148 = local_t2p_l186_9ff616a9ae_146
                                                                    value_149 = _Cell(value_148)
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = local_t2p_l184_b59a86a168_133
                                                                    value_151 = _Cell(value_150)
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = local_t2p_l185_cf50a3ed13_140
                                                                    value_153 = _Cell(value_152)
                                                                    _stmt_stack[-1].append(value_153)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_154 = local_t2p_l178_3fae759af4_76
                                                                            value_155 = _Cell(value_154)
                                                                            _stmt_stack[-1].append(value_155)
                                                                            value_156 = _Cell("schema")
                                                                            _stmt_stack[-1].append(value_156)
                                                                            value_157 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_155, value_156)
                                                                            _stmt_stack[-1].append(value_157)
                                                                            value_158 = _Cell(value_157)
                                                                            _stmt_stack[-1].append(value_158)
                                                                            value_159 = local_t2p_l178_3fae759af4_76
                                                                            value_160 = _Cell(value_159)
                                                                            _stmt_stack[-1].append(value_160)
                                                                            value_161 = _roots.keep(_Vector([value_158, value_160], 2))
                                                                            local_t2p_l187_a8ac76b31e_161 = _roots.bind(_Cell(value_161))
                                                                        value_163 = _roots.keep(local_t2p_l187_a8ac76b31e_161)
                                                                        value_164 = value_163
                                                                    value_165 = _Cell(value_164)
                                                                    _stmt_stack[-1].append(value_165)
                                                                    value_166 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_149, value_151, value_153, value_165)
                                                                    _stmt_stack[-1].append(value_166)
                                                                    value_167 = value_166
                                                        else:
                                                            pass
                                            value_71()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_168():
                                                nonlocal local_t2p_l177_6943ff4e80_64
                                                _stmt_stack.append([])
                                                try:
                                                    value_169 = local_t2p_l176_e12fe5541c_59.get()
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell(value_169)
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = local_t2p_l177_6943ff4e80_64
                                                    value_172 = value_171 + 1.0
                                                    value_173 = _Cell(value_172)
                                                    _stmt_stack[-1].append(value_173)
                                                    value_174 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_170, value_173)
                                                    local_t2p_l177_6943ff4e80_64 = value_174
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_168()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_67:
                                if value_67.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l188_42f5e9db0d_174 = _roots.bind(_Cell(value_67.value))
                                        with _roots.heap.statement_context:
                                            value_176 = None
                                            try:
                                                try:
                                                    def value_178():
                                                        nonlocal local_t2p_l177_6943ff4e80_64
                                                        with _roots.heap.statement_context:
                                                            value_179 = local_t2p_l176_e12fe5541c_59.get()
                                                            _stmt_stack[-1].append(value_179)
                                                            value_180 = _Cell(value_179)
                                                            _stmt_stack[-1].append(value_180)
                                                            value_181 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_180)
                                                    value_178()
                                                except _Thrown as value_177:
                                                    if value_177.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l189_8a5c294126_181 = _roots.bind(_Cell(value_177.value))
                                                    else:
                                                        raise
                                            except BaseException as value_177:
                                                value_176 = value_177
                                            if not isinstance(value_176, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_176):
                                                        pass
                                                except BaseException as value_177:
                                                    value_176 = value_177
                                            if value_176 is not None:
                                                raise value_176
                                        _stmt_stack.append([])
                                        try:
                                            value_183 = local_t2p_l188_42f5e9db0d_174.get()
                                            _stmt_stack[-1].append(value_183)
                                            raise _Thrown("_exception_e18b50ad06c684", value_183, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_67:
                            value_66 = value_67
                        if not isinstance(value_66, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_66):
                                    _stmt_stack.append([])
                                    try:
                                        value_184 = local_t2p_l176_e12fe5541c_59.get()
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_185)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_67:
                                value_66 = value_67
                        if value_66 is not None:
                            raise value_66
            _stmt_stack.append([])
            try:
                value_187 = local_t2p_l170_ee05324780_11.get()
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("Map")
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(True)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_189, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                with _roots.heap.scope_context:
                    try:
                        value_193 = _Vector([], 0)
                        local_t2p_l190_f685e4f0ec_193 = _roots.bind(_Cell(value_193))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_195 = _roots.keep(local_t2p_l190_f685e4f0ec_193)
                    value_196 = value_195
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_192, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_199)
            except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_201 = state.global____npm_cache_packages_e149b34141797f1bdf_4625f17c54.get()
                                        _stmt_stack[-1].append(value_201)
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = _Cell("pendingRecords")
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_202, value_203)
                                        _stmt_stack[-1].append(value_204)
                                        local_t2p_l191_cb775d94fb_204 = value_204
                                        _roots.scopes[-1].append(local_t2p_l191_cb775d94fb_204)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_206 = local_t2p_l191_cb775d94fb_204
                                        value_207 = _Cell(value_206)
                                        _stmt_stack[-1].append(value_207)
                                        value_208 = "get"
                                        value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_208,))
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = _Cell(value_209)
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_207, value_210)
                                        _stmt_stack[-1].append(value_211)
                                        local_t2p_l192_b4c235048b_211 = value_211
                                        _roots.scopes[-1].append(local_t2p_l192_b4c235048b_211)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_213 = local_t2p_l191_cb775d94fb_204
                                        value_214 = _Cell(value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = local_t2p_l192_b4c235048b_211
                                        value_216 = _Cell(value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_214, value_216)
                                        _stmt_stack[-1].append(value_217)
                                        local_t2p_l193_447a231ebb_217 = value_217
                                        _roots.scopes[-1].append(local_t2p_l193_447a231ebb_217)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_219 = local_t2p_l193_447a231ebb_217
                                    value_220 = _Cell(value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = local_t2p_l191_cb775d94fb_204
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = local_t2p_l192_b4c235048b_211
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_225 = local_t2p_l168_b0cb593167_3.get()
                                            value_226 = _Cell(value_225)
                                            value_227 = _Vector([value_226], 1)
                                            local_t2p_l194_cfeac37c04_227 = _roots.bind(_Cell(value_227))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_229 = _roots.keep(local_t2p_l194_cfeac37c04_227)
                                        value_230 = value_229
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_220, value_222, value_224, value_231)
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = value_232
                                local_t2p_l195_c327a541d6_233 = value_233
                                _roots.scopes[-1].append(local_t2p_l195_c327a541d6_233)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_235 = local_t2p_l195_c327a541d6_233
                            value_236 = value_235.tag
                            value_237 = value_236 == 0
                            value_238 = value_237
                            if not value_237:
                                value_239 = local_t2p_l195_c327a541d6_233
                                value_240 = value_239.tag
                                value_241 = value_240 == 1
                                value_238 = value_241
                            if value_238:
                                with _roots.heap.scope_context:
                                    try:
                                        value_243 = _Vector([], 0)
                                        local_t2p_l196_c7afb23433_243 = _roots.bind(_Cell(value_243))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_245 = _roots.keep(local_t2p_l196_c7afb23433_243)
                                    value_246 = value_245
                                value_247 = _Cell(value_246)
                                _stmt_stack[-1].append(value_247)
                                value_248 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_247)
                                _stmt_stack[-1].append(value_248)
                                value_242 = value_248
                            else:
                                value_249 = local_t2p_l195_c327a541d6_233
                                value_242 = value_249
                            value_250 = _roots.keep(value_242)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_251)
                        _stmt_stack[-1].append(value_252)
                        local_t2p_l197_205f8a75d2_252 = _roots.bind(_Cell(value_252))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_254 = local_t2p_l197_205f8a75d2_252.get()
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = _Cell(0.0)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_255, value_256)
                        local_t2p_l198_da5bf2b888_257 = value_257
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_259 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_261 = local_t2p_l198_da5bf2b888_257
                                            value_262 = value_261 >= 0.0
                                            value_263 = value_262
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_263:
                                            break
                                        try:
                                            def value_264():
                                                nonlocal local_t2p_l198_da5bf2b888_257
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_265 = local_t2p_l197_205f8a75d2_252.get()
                                                        _stmt_stack[-1].append(value_265)
                                                        value_266 = _Cell(value_265)
                                                        _stmt_stack[-1].append(value_266)
                                                        value_267 = local_t2p_l198_da5bf2b888_257
                                                        value_268 = _Cell(value_267)
                                                        _stmt_stack[-1].append(value_268)
                                                        value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_266, value_268)
                                                        _stmt_stack[-1].append(value_269)
                                                        local_t2p_l199_7c77063e68_269 = value_269
                                                        _roots.scopes[-1].append(local_t2p_l199_7c77063e68_269)
                                                    with _roots.heap.statement_context:
                                                        value_271 = _Cell("seen")
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = _Cell(False)
                                                        _stmt_stack[-1].append(value_272)
                                                        value_273 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_271, value_272)
                                                        _stmt_stack[-1].append(value_273)
                                                        local_t2p_l200_41909c15b8_273 = value_273
                                                        _roots.scopes[-1].append(local_t2p_l200_41909c15b8_273)
                                                    with _roots.heap.statement_context:
                                                        value_275 = _Cell("names")
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(False)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_275, value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        local_t2p_l201_6cec617665_277 = _roots.bind(_Cell(value_277))
                                                    with _roots.heap.statement_context:
                                                        value_279 = _Cell("rewritten")
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(False)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_279, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        local_t2p_l202_29620d5fd4_281 = value_281
                                                        _roots.scopes[-1].append(local_t2p_l202_29620d5fd4_281)
                                                    with _roots.heap.statement_context:
                                                        value_283 = local_t2p_l200_41909c15b8_273
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_285 = local_t2p_l168_b0cb593167_3.get()
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = _Cell(value_285)
                                                                _stmt_stack[-1].append(value_286)
                                                                value_287 = _Cell("seen")
                                                                _stmt_stack[-1].append(value_287)
                                                                value_288 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_286, value_287)
                                                                _stmt_stack[-1].append(value_288)
                                                                local_t2p_l203_4e0e49947a_288 = value_288
                                                                _roots.scopes[-1].append(local_t2p_l203_4e0e49947a_288)
                                                            with _roots.heap.statement_context:
                                                                value_290 = local_t2p_l203_4e0e49947a_288
                                                                value_291 = _Cell(value_290)
                                                                _stmt_stack[-1].append(value_291)
                                                                value_292 = "get"
                                                                value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                                                _stmt_stack[-1].append(value_293)
                                                                value_294 = _Cell(value_293)
                                                                _stmt_stack[-1].append(value_294)
                                                                value_295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_291, value_294)
                                                                _stmt_stack[-1].append(value_295)
                                                                local_t2p_l204_5d2babe075_295 = value_295
                                                                _roots.scopes[-1].append(local_t2p_l204_5d2babe075_295)
                                                            with _roots.heap.statement_context:
                                                                value_297 = local_t2p_l203_4e0e49947a_288
                                                                value_298 = _Cell(value_297)
                                                                _stmt_stack[-1].append(value_298)
                                                                value_299 = local_t2p_l204_5d2babe075_295
                                                                value_300 = _Cell(value_299)
                                                                _stmt_stack[-1].append(value_300)
                                                                value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_298, value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                local_t2p_l205_1523613f66_301 = value_301
                                                                _roots.scopes[-1].append(local_t2p_l205_1523613f66_301)
                                                            value_303 = local_t2p_l205_1523613f66_301
                                                            value_304 = _Cell(value_303)
                                                            _stmt_stack[-1].append(value_304)
                                                            value_305 = local_t2p_l203_4e0e49947a_288
                                                            value_306 = _Cell(value_305)
                                                            _stmt_stack[-1].append(value_306)
                                                            value_307 = local_t2p_l204_5d2babe075_295
                                                            value_308 = _Cell(value_307)
                                                            _stmt_stack[-1].append(value_308)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_309 = local_t2p_l199_7c77063e68_269
                                                                    value_310 = _Cell(value_309)
                                                                    value_311 = _Vector([value_310], 1)
                                                                    local_t2p_l206_5d7f623191_311 = _roots.bind(_Cell(value_311))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_313 = _roots.keep(local_t2p_l206_5d7f623191_311)
                                                                value_314 = value_313
                                                            value_315 = _Cell(value_314)
                                                            _stmt_stack[-1].append(value_315)
                                                            value_316 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_304, value_306, value_308, value_315)
                                                            _stmt_stack[-1].append(value_316)
                                                            value_317 = value_316
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_284, value_318)
                                                    with _roots.heap.statement_context:
                                                        value_320 = local_t2p_l201_6cec617665_277.get()
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = _Cell(value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_322 = local_t2p_l200_41909c15b8_273
                                                                                value_323 = _Cell(value_322)
                                                                                _stmt_stack[-1].append(value_323)
                                                                                value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                                                                _stmt_stack[-1].append(value_324)
                                                                                local_t2p_l207_f203ca8f52_324 = value_324
                                                                                _roots.scopes[-1].append(local_t2p_l207_f203ca8f52_324)
                                                                            value_326 = local_t2p_l207_f203ca8f52_324
                                                                            value_327 = value_326.tag
                                                                            value_328 = value_327 == 0
                                                                            value_329 = value_328
                                                                            if not value_328:
                                                                                value_330 = local_t2p_l207_f203ca8f52_324
                                                                                value_331 = value_330.tag
                                                                                value_332 = value_331 == 1
                                                                                value_329 = value_332
                                                                            if value_329:
                                                                                value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_334)
                                                                                value_333 = value_334
                                                                            else:
                                                                                value_335 = local_t2p_l207_f203ca8f52_324
                                                                                value_336 = _Cell(value_335)
                                                                                _stmt_stack[-1].append(value_336)
                                                                                value_337 = _Cell("def")
                                                                                _stmt_stack[-1].append(value_337)
                                                                                value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_336, value_337)
                                                                                _stmt_stack[-1].append(value_338)
                                                                                value_333 = value_338
                                                                            value_339 = _roots.keep(value_333)
                                                                        local_t2p_l208_22c452a454_339 = value_339
                                                                        _roots.scopes[-1].append(local_t2p_l208_22c452a454_339)
                                                                    value_341 = local_t2p_l208_22c452a454_339
                                                                    value_342 = value_341.tag
                                                                    value_343 = value_342 == 0
                                                                    value_344 = value_343
                                                                    if not value_343:
                                                                        value_345 = local_t2p_l208_22c452a454_339
                                                                        value_346 = value_345.tag
                                                                        value_347 = value_346 == 1
                                                                        value_344 = value_347
                                                                    if value_344:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_349 = local_t2p_l200_41909c15b8_273
                                                                                value_350 = _Cell(value_349)
                                                                                _stmt_stack[-1].append(value_350)
                                                                                value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                                                                                _stmt_stack[-1].append(value_351)
                                                                                local_t2p_l209_724b6680cc_351 = value_351
                                                                                _roots.scopes[-1].append(local_t2p_l209_724b6680cc_351)
                                                                            value_353 = local_t2p_l209_724b6680cc_351
                                                                            value_354 = value_353.tag
                                                                            value_355 = value_354 == 0
                                                                            value_356 = value_355
                                                                            if not value_355:
                                                                                value_357 = local_t2p_l209_724b6680cc_351
                                                                                value_358 = value_357.tag
                                                                                value_359 = value_358 == 1
                                                                                value_356 = value_359
                                                                            if value_356:
                                                                                value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_361)
                                                                                value_360 = value_361
                                                                            else:
                                                                                value_362 = local_t2p_l209_724b6680cc_351
                                                                                value_363 = _Cell(value_362)
                                                                                _stmt_stack[-1].append(value_363)
                                                                                value_364 = _Cell("schema")
                                                                                _stmt_stack[-1].append(value_364)
                                                                                value_365 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_363, value_364)
                                                                                _stmt_stack[-1].append(value_365)
                                                                                value_360 = value_365
                                                                            value_366 = _roots.keep(value_360)
                                                                        value_348 = value_366
                                                                    else:
                                                                        value_367 = local_t2p_l208_22c452a454_339
                                                                        value_348 = value_367
                                                                    value_368 = _roots.keep(value_348)
                                                                local_t2p_l210_0f00f135c2_368 = value_368
                                                                _roots.scopes[-1].append(local_t2p_l210_0f00f135c2_368)
                                                            value_370 = local_t2p_l210_0f00f135c2_368
                                                            value_371 = value_370.tag
                                                            value_372 = value_371 == 0
                                                            value_373 = value_372
                                                            if not value_372:
                                                                value_374 = local_t2p_l210_0f00f135c2_368
                                                                value_375 = value_374.tag
                                                                value_376 = value_375 == 1
                                                                value_373 = value_376
                                                            if value_373:
                                                                value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_378)
                                                                value_377 = value_378
                                                            else:
                                                                value_379 = local_t2p_l210_0f00f135c2_368
                                                                value_380 = _Cell(value_379)
                                                                _stmt_stack[-1].append(value_380)
                                                                value_381 = _Cell("propertyNames")
                                                                _stmt_stack[-1].append(value_381)
                                                                value_382 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_380, value_381)
                                                                _stmt_stack[-1].append(value_382)
                                                                value_377 = value_382
                                                            value_383 = _roots.keep(value_377)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_321, value_384)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_386 = local_t2p_l201_6cec617665_277.get()
                                                                _stmt_stack[-1].append(value_386)
                                                                value_387 = _Cell(value_386)
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_387)
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = _Cell(value_388)
                                                                _stmt_stack[-1].append(value_389)
                                                                value_390 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_389)
                                                                value_391 = not (value_390)
                                                                value_392 = value_391
                                                                value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_392,))
                                                                _stmt_stack[-1].append(value_393)
                                                                local_t2p_l211_804722c2e7_393 = _roots.bind(_Cell(value_393))
                                                            with _roots.heap.statement_context:
                                                                while True:
                                                                    try:
                                                                        value_395 = True
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    if not value_395:
                                                                        break
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_396 = local_t2p_l211_804722c2e7_393.get()
                                                                            _stmt_stack[-1].append(value_396)
                                                                            value_397 = _Cell(value_396)
                                                                            _stmt_stack[-1].append(value_397)
                                                                            value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_397)
                                                                            value_399 = not (value_398)
                                                                            if value_399:
                                                                                with _roots.heap.statement_context:
                                                                                    value_400 = local_t2p_l201_6cec617665_277.get()
                                                                                    _stmt_stack[-1].append(value_400)
                                                                                    value_401 = _Cell(value_400)
                                                                                    _stmt_stack[-1].append(value_401)
                                                                                    value_402 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_401)
                                                                                    _stmt_stack[-1].append(value_402)
                                                                                    value_403 = _Cell(value_402)
                                                                                    _stmt_stack[-1].append(value_403)
                                                                                    value_404 = True
                                                                                    value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_404,))
                                                                                    _stmt_stack[-1].append(value_405)
                                                                                    value_406 = _Cell(value_405)
                                                                                    _stmt_stack[-1].append(value_406)
                                                                                    value_407 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_403, value_406)
                                                                                    value_408 = value_407
                                                                                    value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_408,))
                                                                                    _stmt_stack[-1].append(value_409)
                                                                                    local_t2p_l211_804722c2e7_393.value = value_409
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            value_410 = local_t2p_l211_804722c2e7_393.get()
                                                                            _stmt_stack[-1].append(value_410)
                                                                            value_411 = _Cell(value_410)
                                                                            _stmt_stack[-1].append(value_411)
                                                                            value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_411)
                                                                            value_413 = not (value_412)
                                                                            if value_413:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_414 = local_t2p_l170_ee05324780_11.get()
                                                                                            _stmt_stack[-1].append(value_414)
                                                                                            value_415 = _Cell(value_414)
                                                                                            _stmt_stack[-1].append(value_415)
                                                                                            value_416 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_415)
                                                                                            _stmt_stack[-1].append(value_416)
                                                                                            local_t2p_l212_c44a312e45_416 = value_416
                                                                                            _roots.scopes[-1].append(local_t2p_l212_c44a312e45_416)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_418 = local_t2p_l212_c44a312e45_416
                                                                                            value_419 = _Cell(value_418)
                                                                                            _stmt_stack[-1].append(value_419)
                                                                                            value_420 = "has"
                                                                                            value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_420,))
                                                                                            _stmt_stack[-1].append(value_421)
                                                                                            value_422 = _Cell(value_421)
                                                                                            _stmt_stack[-1].append(value_422)
                                                                                            value_423 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_419, value_422)
                                                                                            _stmt_stack[-1].append(value_423)
                                                                                            local_t2p_l213_82c75efeee_423 = value_423
                                                                                            _roots.scopes[-1].append(local_t2p_l213_82c75efeee_423)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_425 = local_t2p_l212_c44a312e45_416
                                                                                            value_426 = _Cell(value_425)
                                                                                            _stmt_stack[-1].append(value_426)
                                                                                            value_427 = local_t2p_l213_82c75efeee_423
                                                                                            value_428 = _Cell(value_427)
                                                                                            _stmt_stack[-1].append(value_428)
                                                                                            value_429 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_426, value_428)
                                                                                            _stmt_stack[-1].append(value_429)
                                                                                            local_t2p_l214_0cab2ba1c0_429 = value_429
                                                                                            _roots.scopes[-1].append(local_t2p_l214_0cab2ba1c0_429)
                                                                                        value_431 = local_t2p_l214_0cab2ba1c0_429
                                                                                        value_432 = _Cell(value_431)
                                                                                        _stmt_stack[-1].append(value_432)
                                                                                        value_433 = local_t2p_l212_c44a312e45_416
                                                                                        value_434 = _Cell(value_433)
                                                                                        _stmt_stack[-1].append(value_434)
                                                                                        value_435 = local_t2p_l213_82c75efeee_423
                                                                                        value_436 = _Cell(value_435)
                                                                                        _stmt_stack[-1].append(value_436)
                                                                                        def value_437():
                                                                                            nonlocal local_t2p_l198_da5bf2b888_257
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_438 = local_t2p_l201_6cec617665_277.get()
                                                                                                    _stmt_stack[-1].append(value_438)
                                                                                                    value_439 = _Cell(value_438)
                                                                                                    _stmt_stack[-1].append(value_439)
                                                                                                    value_440 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_439)
                                                                                                    _stmt_stack[-1].append(value_440)
                                                                                                    value_441 = _Cell(value_440)
                                                                                                    _stmt_stack[-1].append(value_441)
                                                                                                    value_442 = _roots.keep(_Vector([value_441], 1))
                                                                                                    local_t2p_l215_d22d0faa12_442 = _roots.bind(_Cell(value_442))
                                                                                                value_444 = _roots.keep(local_t2p_l215_d22d0faa12_442)
                                                                                                value_445 = value_444
                                                                                            return value_445
                                                                                        value_446 = _roots.keep(value_437())
                                                                                        value_447 = _Cell(value_446)
                                                                                        _stmt_stack[-1].append(value_447)
                                                                                        value_448 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_432, value_434, value_436, value_447)
                                                                                        _stmt_stack[-1].append(value_448)
                                                                                        value_449 = value_448
                                                                                    local_t2p_l211_804722c2e7_393.value = value_449
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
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
                                                            value_450 = local_t2p_l211_804722c2e7_393.get()
                                                            _stmt_stack[-1].append(value_450)
                                                            value_451 = value_450
                                                        value_452 = _Cell(value_451)
                                                        _stmt_stack[-1].append(value_452)
                                                        value_453 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_452)
                                                        if value_453:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_454 = local_t2p_l202_29620d5fd4_281
                                                        value_455 = _Cell(value_454)
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_json_schema_processors_js:21968")
                                                        _stmt_stack[-1].append(value_456)
                                                        value_457 = _Cell("stringifyKeyNames")
                                                        _stmt_stack[-1].append(value_457)
                                                        value_458 = _Cell(3.0)
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = _Cell("function stringifyKeyNames(bySchema, json, visited) {\n    // an extracted key that rewrites cannot go on sharing its definition — the string form a key position needs is not the number form every other reference wants — so it inlines. One that does not rewrite keeps the `$ref`.\n    if (json.$ref) {\n        // a recursive key holds its own reference inside its definition, so a node already on the path is left alone rather than resolved again\n        if (visited.has(json))\n            return json;\n        visited.add(json);\n        const def = bySchema.get(json)?.def;\n        if (!def)\n            return json;\n        const inlined = stringifyKeyNames(bySchema, def, visited);\n        return inlined === def ? json : inlined;\n    }\n    for (const keyword of [\"anyOf\", \"oneOf\"]) {\n        const branches = json[keyword];\n        if (!Array.isArray(branches))\n            continue;\n        const mapped = branches.map((branch) => stringifyKeyNames(bySchema, branch, visited));\n        // rebuilding regardless would detach a key that had nothing to re-express, dropping its `$ref` and leaking the internal `id`\n        if (mapped.some((branch, i) => branch !== branches[i]))\n            json = { ...json, [keyword]: mapped };\n    }\n    // a member that already admits a string leaves the key unconstrained, so the node's own type re-expresses only when every member is numeric\n    const types = Array.isArray(json.type) ? json.type : [json.type];\n    const numericType = !types.includes(\"string\") && types.some((t) => t === \"number\" || t === \"integer\");\n    // a heterogeneous key carries no type at all, so its numeric members are caught here instead\n    const values = json.enum ?? (json.const !== undefined ? [json.const] : undefined);\n    if (!numericType && !values?.some((v) => typeof v === \"number\"))\n        return json;\n    const { minimum, maximum, exclusiveMinimum, exclusiveMaximum, multipleOf, format, id, ...rest } = json;\n    if (rest.enum)\n        rest.enum = rest.enum.map((v) => (typeof v === \"number\" ? String(v) : v));\n    else if (typeof rest.const === \"number\")\n        rest.const = String(rest.const);\n    // a heterogeneous key keeps its absent type: the stringified members already say what a key may be\n    if (!numericType)\n        return rest;\n    rest.type = \"string\";\n    if (!values)\n        rest.pattern = (types.includes(\"number\") ? regexes.number : regexes.integer).source;\n    return rest;\n}")
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = _Cell(True)
                                                        _stmt_stack[-1].append(value_460)
                                                        value_461 = _Cell(True)
                                                        _stmt_stack[-1].append(value_461)
                                                        def value_462():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_462()
                                                            return _Function(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34, invoke, clone, state._function_code(unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_8f9f5c9c34), (state, ))
                                                        value_463 = _roots.keep(value_462())
                                                        value_464 = _Cell(value_463)
                                                        _stmt_stack[-1].append(value_464)
                                                        value_465 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_456, value_457, value_458, value_459, value_460, value_461, value_464)
                                                        _stmt_stack[-1].append(value_465)
                                                        value_466 = _Cell(value_465)
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = _Cell(value_467)
                                                        _stmt_stack[-1].append(value_468)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_469 = local_t2p_l169_cfb1510321_7.get()
                                                                _stmt_stack[-1].append(value_469)
                                                                value_470 = _Cell(value_469)
                                                                _stmt_stack[-1].append(value_470)
                                                                value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470)
                                                                _stmt_stack[-1].append(value_471)
                                                                value_472 = _Cell(value_471)
                                                                _stmt_stack[-1].append(value_472)
                                                                value_473 = local_t2p_l201_6cec617665_277.get()
                                                                _stmt_stack[-1].append(value_473)
                                                                value_474 = _Cell(value_473)
                                                                _stmt_stack[-1].append(value_474)
                                                                value_475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_474)
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = _Cell(value_475)
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = _Cell("Set")
                                                                _stmt_stack[-1].append(value_477)
                                                                value_478 = _Cell(True)
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_477, value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                value_480 = _Cell(value_479)
                                                                _stmt_stack[-1].append(value_480)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_481 = _Vector([], 0)
                                                                        local_t2p_l216_8c17a7d239_481 = _roots.bind(_Cell(value_481))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_483 = _roots.keep(local_t2p_l216_8c17a7d239_481)
                                                                    value_484 = value_483
                                                                value_485 = _Cell(value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_480, value_485)
                                                                _stmt_stack[-1].append(value_486)
                                                                value_487 = _Cell(value_486)
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = _roots.keep(_Vector([value_472, value_476, value_487], 3))
                                                                local_t2p_l217_b4ca42f6f8_488 = _roots.bind(_Cell(value_488))
                                                            value_490 = _roots.keep(local_t2p_l217_b4ca42f6f8_488)
                                                            value_491 = value_490
                                                        value_492 = _Cell(value_491)
                                                        _stmt_stack[-1].append(value_492)
                                                        value_493 = _Cell("stringifyKeyNames")
                                                        _stmt_stack[-1].append(value_493)
                                                        value_494 = _Cell(True)
                                                        _stmt_stack[-1].append(value_494)
                                                        value_495 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_466, value_468, value_492, value_493, value_494)
                                                        _stmt_stack[-1].append(value_495)
                                                        value_496 = _Cell(value_495)
                                                        _stmt_stack[-1].append(value_496)
                                                        value_497 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_455, value_496)
                                                    with _roots.heap.statement_context:
                                                        value_498 = local_t2p_l202_29620d5fd4_281
                                                        value_499 = _Cell(value_498)
                                                        _stmt_stack[-1].append(value_499)
                                                        value_500 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_499)
                                                        _stmt_stack[-1].append(value_500)
                                                        value_501 = _Cell(value_500)
                                                        _stmt_stack[-1].append(value_501)
                                                        value_502 = local_t2p_l201_6cec617665_277.get()
                                                        _stmt_stack[-1].append(value_502)
                                                        value_503 = _Cell(value_502)
                                                        _stmt_stack[-1].append(value_503)
                                                        value_504 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_503)
                                                        _stmt_stack[-1].append(value_504)
                                                        value_505 = _Cell(value_504)
                                                        _stmt_stack[-1].append(value_505)
                                                        value_506 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_501, value_505)
                                                        value_507 = not (value_506)
                                                        value_508 = value_507
                                                        value_509 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_508,))
                                                        _stmt_stack[-1].append(value_509)
                                                        value_510 = _Cell(value_509)
                                                        _stmt_stack[-1].append(value_510)
                                                        value_511 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_510)
                                                        if value_511:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_512 = local_t2p_l170_ee05324780_11.get()
                                                                        _stmt_stack[-1].append(value_512)
                                                                        value_513 = _Cell(value_512)
                                                                        _stmt_stack[-1].append(value_513)
                                                                        value_514 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_513)
                                                                        _stmt_stack[-1].append(value_514)
                                                                        local_t2p_l218_d0778f7314_514 = value_514
                                                                        _roots.scopes[-1].append(local_t2p_l218_d0778f7314_514)
                                                                    with _roots.heap.statement_context:
                                                                        value_516 = local_t2p_l218_d0778f7314_514
                                                                        value_517 = _Cell(value_516)
                                                                        _stmt_stack[-1].append(value_517)
                                                                        value_518 = "set"
                                                                        value_519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_518,))
                                                                        _stmt_stack[-1].append(value_519)
                                                                        value_520 = _Cell(value_519)
                                                                        _stmt_stack[-1].append(value_520)
                                                                        value_521 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_517, value_520)
                                                                        _stmt_stack[-1].append(value_521)
                                                                        local_t2p_l219_02df5149c4_521 = value_521
                                                                        _roots.scopes[-1].append(local_t2p_l219_02df5149c4_521)
                                                                    with _roots.heap.statement_context:
                                                                        value_523 = local_t2p_l218_d0778f7314_514
                                                                        value_524 = _Cell(value_523)
                                                                        _stmt_stack[-1].append(value_524)
                                                                        value_525 = local_t2p_l219_02df5149c4_521
                                                                        value_526 = _Cell(value_525)
                                                                        _stmt_stack[-1].append(value_526)
                                                                        value_527 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_524, value_526)
                                                                        _stmt_stack[-1].append(value_527)
                                                                        local_t2p_l220_e44eb8cb0e_527 = value_527
                                                                        _roots.scopes[-1].append(local_t2p_l220_e44eb8cb0e_527)
                                                                    value_529 = local_t2p_l220_e44eb8cb0e_527
                                                                    value_530 = _Cell(value_529)
                                                                    _stmt_stack[-1].append(value_530)
                                                                    value_531 = local_t2p_l218_d0778f7314_514
                                                                    value_532 = _Cell(value_531)
                                                                    _stmt_stack[-1].append(value_532)
                                                                    value_533 = local_t2p_l219_02df5149c4_521
                                                                    value_534 = _Cell(value_533)
                                                                    _stmt_stack[-1].append(value_534)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_535 = local_t2p_l201_6cec617665_277.get()
                                                                            _stmt_stack[-1].append(value_535)
                                                                            value_536 = _Cell(value_535)
                                                                            _stmt_stack[-1].append(value_536)
                                                                            value_537 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_536)
                                                                            _stmt_stack[-1].append(value_537)
                                                                            value_538 = _Cell(value_537)
                                                                            _stmt_stack[-1].append(value_538)
                                                                            value_539 = local_t2p_l202_29620d5fd4_281
                                                                            value_540 = _Cell(value_539)
                                                                            _stmt_stack[-1].append(value_540)
                                                                            value_541 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_540)
                                                                            _stmt_stack[-1].append(value_541)
                                                                            value_542 = _Cell(value_541)
                                                                            _stmt_stack[-1].append(value_542)
                                                                            value_543 = _roots.keep(_Vector([value_538, value_542], 2))
                                                                            local_t2p_l221_d6c300ab65_543 = _roots.bind(_Cell(value_543))
                                                                        value_545 = _roots.keep(local_t2p_l221_d6c300ab65_543)
                                                                        value_546 = value_545
                                                                    value_547 = _Cell(value_546)
                                                                    _stmt_stack[-1].append(value_547)
                                                                    value_548 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_530, value_532, value_534, value_547)
                                                                    _stmt_stack[-1].append(value_548)
                                                                    value_549 = value_548
                                                        else:
                                                            pass
                                            value_264()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_550():
                                                nonlocal local_t2p_l198_da5bf2b888_257
                                                _stmt_stack.append([])
                                                try:
                                                    value_551 = local_t2p_l197_205f8a75d2_252.get()
                                                    _stmt_stack[-1].append(value_551)
                                                    value_552 = _Cell(value_551)
                                                    _stmt_stack[-1].append(value_552)
                                                    value_553 = local_t2p_l198_da5bf2b888_257
                                                    value_554 = value_553 + 1.0
                                                    value_555 = _Cell(value_554)
                                                    _stmt_stack[-1].append(value_555)
                                                    value_556 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_552, value_555)
                                                    local_t2p_l198_da5bf2b888_257 = value_556
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_550()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_260:
                                if value_260.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l222_6f0d581dde_556 = _roots.bind(_Cell(value_260.value))
                                        with _roots.heap.statement_context:
                                            value_558 = None
                                            try:
                                                try:
                                                    def value_560():
                                                        nonlocal local_t2p_l198_da5bf2b888_257
                                                        with _roots.heap.statement_context:
                                                            value_561 = local_t2p_l197_205f8a75d2_252.get()
                                                            _stmt_stack[-1].append(value_561)
                                                            value_562 = _Cell(value_561)
                                                            _stmt_stack[-1].append(value_562)
                                                            value_563 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_562)
                                                    value_560()
                                                except _Thrown as value_559:
                                                    if value_559.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l223_5ab93ccfa9_563 = _roots.bind(_Cell(value_559.value))
                                                    else:
                                                        raise
                                            except BaseException as value_559:
                                                value_558 = value_559
                                            if not isinstance(value_558, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_558):
                                                        pass
                                                except BaseException as value_559:
                                                    value_558 = value_559
                                            if value_558 is not None:
                                                raise value_558
                                        _stmt_stack.append([])
                                        try:
                                            value_565 = local_t2p_l222_6f0d581dde_556.get()
                                            _stmt_stack[-1].append(value_565)
                                            raise _Thrown("_exception_e18b50ad06c684", value_565, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_260:
                            value_259 = value_260
                        if not isinstance(value_259, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_259):
                                    _stmt_stack.append([])
                                    try:
                                        value_566 = local_t2p_l197_205f8a75d2_252.get()
                                        _stmt_stack[-1].append(value_566)
                                        value_567 = _Cell(value_566)
                                        _stmt_stack[-1].append(value_567)
                                        value_568 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_567)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_260:
                                value_259 = value_260
                        if value_259 is not None:
                            raise value_259
            _stmt_stack.append([])
            try:
                value_569 = local_t2p_l170_ee05324780_11.get()
                _stmt_stack[-1].append(value_569)
                value_570 = _Cell(value_569)
                _stmt_stack[-1].append(value_570)
                value_571 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_570)
                _stmt_stack[-1].append(value_571)
                value_572 = _Cell(value_571)
                _stmt_stack[-1].append(value_572)
                value_573 = _Cell("size")
                _stmt_stack[-1].append(value_573)
                value_574 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_572, value_573)
                _stmt_stack[-1].append(value_574)
                value_575 = _Cell(value_574)
                _stmt_stack[-1].append(value_575)
                value_576 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_575)
                value_577 = not (value_576)
                value_578 = value_577
                value_579 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_578,))
                _stmt_stack[-1].append(value_579)
                value_580 = _Cell(value_579)
                _stmt_stack[-1].append(value_580)
                value_581 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_580)
                if value_581:
                    _stmt_stack.append([])
                    try:
                        value_582 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_582)
                        raise _Return(value_582)
                    except (_Return, _Thrown) as _stmt_error:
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_583 = local_t2p_l168_b0cb593167_3.get()
                                _stmt_stack[-1].append(value_583)
                                value_584 = _Cell(value_583)
                                _stmt_stack[-1].append(value_584)
                                value_585 = _Cell("seen")
                                _stmt_stack[-1].append(value_585)
                                value_586 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_584, value_585)
                                _stmt_stack[-1].append(value_586)
                                local_t2p_l224_cf6aece5de_586 = value_586
                                _roots.scopes[-1].append(local_t2p_l224_cf6aece5de_586)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_588 = local_t2p_l224_cf6aece5de_586
                                value_589 = _Cell(value_588)
                                _stmt_stack[-1].append(value_589)
                                value_590 = "values"
                                value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_590,))
                                _stmt_stack[-1].append(value_591)
                                value_592 = _Cell(value_591)
                                _stmt_stack[-1].append(value_592)
                                value_593 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_589, value_592)
                                _stmt_stack[-1].append(value_593)
                                local_t2p_l225_a8efe57cb0_593 = value_593
                                _roots.scopes[-1].append(local_t2p_l225_a8efe57cb0_593)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_595 = local_t2p_l224_cf6aece5de_586
                                value_596 = _Cell(value_595)
                                _stmt_stack[-1].append(value_596)
                                value_597 = local_t2p_l225_a8efe57cb0_593
                                value_598 = _Cell(value_597)
                                _stmt_stack[-1].append(value_598)
                                value_599 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_596, value_598)
                                _stmt_stack[-1].append(value_599)
                                local_t2p_l226_6c9e9c148d_599 = value_599
                                _roots.scopes[-1].append(local_t2p_l226_6c9e9c148d_599)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_601 = local_t2p_l226_6c9e9c148d_599
                            value_602 = _Cell(value_601)
                            _stmt_stack[-1].append(value_602)
                            value_603 = local_t2p_l224_cf6aece5de_586
                            value_604 = _Cell(value_603)
                            _stmt_stack[-1].append(value_604)
                            value_605 = local_t2p_l225_a8efe57cb0_593
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            with _roots.heap.scope_context:
                                try:
                                    value_607 = _Vector([], 0)
                                    local_t2p_l227_2d4d13c241_607 = _roots.bind(_Cell(value_607))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_609 = _roots.keep(local_t2p_l227_2d4d13c241_607)
                                value_610 = value_609
                            value_611 = _Cell(value_610)
                            _stmt_stack[-1].append(value_611)
                            value_612 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_602, value_604, value_606, value_611)
                            _stmt_stack[-1].append(value_612)
                            value_613 = value_612
                        value_614 = _Cell(value_613)
                        _stmt_stack[-1].append(value_614)
                        value_615 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_614)
                        _stmt_stack[-1].append(value_615)
                        local_t2p_l228_6a7fb1bc94_615 = _roots.bind(_Cell(value_615))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_617 = local_t2p_l228_6a7fb1bc94_615.get()
                        _stmt_stack[-1].append(value_617)
                        value_618 = _Cell(value_617)
                        _stmt_stack[-1].append(value_618)
                        value_619 = _Cell(0.0)
                        _stmt_stack[-1].append(value_619)
                        value_620 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_618, value_619)
                        local_t2p_l229_5aaa784563_620 = value_620
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_622 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_624 = local_t2p_l229_5aaa784563_620
                                            value_625 = value_624 >= 0.0
                                            value_626 = value_625
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_626:
                                            break
                                        try:
                                            def value_627():
                                                nonlocal local_t2p_l229_5aaa784563_620
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_628 = local_t2p_l228_6a7fb1bc94_615.get()
                                                        _stmt_stack[-1].append(value_628)
                                                        value_629 = _Cell(value_628)
                                                        _stmt_stack[-1].append(value_629)
                                                        value_630 = local_t2p_l229_5aaa784563_620
                                                        value_631 = _Cell(value_630)
                                                        _stmt_stack[-1].append(value_631)
                                                        value_632 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_629, value_631)
                                                        _stmt_stack[-1].append(value_632)
                                                        local_t2p_l230_8e22a7c75d_632 = value_632
                                                        _roots.scopes[-1].append(local_t2p_l230_8e22a7c75d_632)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_634 = local_t2p_l230_8e22a7c75d_632
                                                                        value_635 = _Cell(value_634)
                                                                        _stmt_stack[-1].append(value_635)
                                                                        value_636 = _Cell("schema")
                                                                        _stmt_stack[-1].append(value_636)
                                                                        value_637 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_635, value_636)
                                                                        _stmt_stack[-1].append(value_637)
                                                                        value_638 = _Cell(value_637)
                                                                        _stmt_stack[-1].append(value_638)
                                                                        value_639 = local_t2p_l230_8e22a7c75d_632
                                                                        value_640 = _Cell(value_639)
                                                                        _stmt_stack[-1].append(value_640)
                                                                        value_641 = _Cell("def")
                                                                        _stmt_stack[-1].append(value_641)
                                                                        value_642 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_640, value_641)
                                                                        _stmt_stack[-1].append(value_642)
                                                                        value_643 = _Cell(value_642)
                                                                        _stmt_stack[-1].append(value_643)
                                                                        value_644 = _roots.keep(_Vector([value_638, value_643], 2))
                                                                        local_t2p_l231_a364d5672e_644 = _roots.bind(_Cell(value_644))
                                                                    value_646 = _roots.keep(local_t2p_l231_a364d5672e_644)
                                                                    value_647 = value_646
                                                                value_648 = _Cell(value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                value_649 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_648)
                                                                _stmt_stack[-1].append(value_649)
                                                                value_650 = _Cell(value_649)
                                                                _stmt_stack[-1].append(value_650)
                                                                value_651 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_650)
                                                                _stmt_stack[-1].append(value_651)
                                                                local_t2p_l232_30d45adcf1_651 = _roots.bind(_Cell(value_651))
                                                            with _roots.heap.statement_context:
                                                                value_653 = local_t2p_l232_30d45adcf1_651.get()
                                                                _stmt_stack[-1].append(value_653)
                                                                value_654 = _Cell(value_653)
                                                                _stmt_stack[-1].append(value_654)
                                                                value_655 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_655)
                                                                value_656 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_654, value_655)
                                                                local_t2p_l233_e0ea624ee3_656 = value_656
                                                            with _roots.heap.statement_context:
                                                                value_658 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_660 = local_t2p_l233_e0ea624ee3_656
                                                                                    value_661 = value_660 >= 0.0
                                                                                    value_662 = value_661
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_662:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_663 = local_t2p_l232_30d45adcf1_651.get()
                                                                                            _stmt_stack[-1].append(value_663)
                                                                                            value_664 = _Cell(value_663)
                                                                                            _stmt_stack[-1].append(value_664)
                                                                                            value_665 = local_t2p_l233_e0ea624ee3_656
                                                                                            value_666 = _Cell(value_665)
                                                                                            _stmt_stack[-1].append(value_666)
                                                                                            value_667 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_664, value_666)
                                                                                            _stmt_stack[-1].append(value_667)
                                                                                            local_t2p_l234_99f8724dff_667 = _roots.bind(_Cell(value_667))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_669 = _Cell("rewritten")
                                                                                            _stmt_stack[-1].append(value_669)
                                                                                            value_670 = _Cell(False)
                                                                                            _stmt_stack[-1].append(value_670)
                                                                                            value_671 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_669, value_670)
                                                                                            _stmt_stack[-1].append(value_671)
                                                                                            local_t2p_l235_26c22d455c_671 = _roots.bind(_Cell(value_671))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_673 = local_t2p_l235_26c22d455c_671.get()
                                                                                            _stmt_stack[-1].append(value_673)
                                                                                            value_674 = _Cell(value_673)
                                                                                            _stmt_stack[-1].append(value_674)
                                                                                            def value_675():
                                                                                                nonlocal local_t2p_l229_5aaa784563_620, local_t2p_l233_e0ea624ee3_656
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_676 = local_t2p_l234_99f8724dff_667.get()
                                                                                                        local_t2p_l236_fe30b3e5b5_676 = value_676
                                                                                                        _roots.scopes[-1].append(local_t2p_l236_fe30b3e5b5_676)
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_678 = local_t2p_l236_fe30b3e5b5_676
                                                                                                    value_679 = _Cell(value_678)
                                                                                                    _stmt_stack[-1].append(value_679)
                                                                                                    value_680 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_679)
                                                                                                    if value_680:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_682 = local_t2p_l170_ee05324780_11.get()
                                                                                                                _stmt_stack[-1].append(value_682)
                                                                                                                value_683 = _Cell(value_682)
                                                                                                                _stmt_stack[-1].append(value_683)
                                                                                                                value_684 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_683)
                                                                                                                _stmt_stack[-1].append(value_684)
                                                                                                                local_t2p_l237_c486ecb3d7_684 = value_684
                                                                                                                _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_684)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_686 = local_t2p_l237_c486ecb3d7_684
                                                                                                                value_687 = _Cell(value_686)
                                                                                                                _stmt_stack[-1].append(value_687)
                                                                                                                value_688 = "get"
                                                                                                                value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_688,))
                                                                                                                _stmt_stack[-1].append(value_689)
                                                                                                                value_690 = _Cell(value_689)
                                                                                                                _stmt_stack[-1].append(value_690)
                                                                                                                value_691 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_687, value_690)
                                                                                                                _stmt_stack[-1].append(value_691)
                                                                                                                local_t2p_l238_82cc8a8f4f_691 = value_691
                                                                                                                _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_691)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_693 = local_t2p_l237_c486ecb3d7_684
                                                                                                                value_694 = _Cell(value_693)
                                                                                                                _stmt_stack[-1].append(value_694)
                                                                                                                value_695 = local_t2p_l238_82cc8a8f4f_691
                                                                                                                value_696 = _Cell(value_695)
                                                                                                                _stmt_stack[-1].append(value_696)
                                                                                                                value_697 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_694, value_696)
                                                                                                                _stmt_stack[-1].append(value_697)
                                                                                                                local_t2p_l239_4a1fc9c484_697 = value_697
                                                                                                                _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_697)
                                                                                                            value_699 = local_t2p_l239_4a1fc9c484_697
                                                                                                            value_700 = _Cell(value_699)
                                                                                                            _stmt_stack[-1].append(value_700)
                                                                                                            value_701 = local_t2p_l237_c486ecb3d7_684
                                                                                                            value_702 = _Cell(value_701)
                                                                                                            _stmt_stack[-1].append(value_702)
                                                                                                            value_703 = local_t2p_l238_82cc8a8f4f_691
                                                                                                            value_704 = _Cell(value_703)
                                                                                                            _stmt_stack[-1].append(value_704)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_705 = local_t2p_l234_99f8724dff_667.get()
                                                                                                                    _stmt_stack[-1].append(value_705)
                                                                                                                    value_706 = _Cell(value_705)
                                                                                                                    _stmt_stack[-1].append(value_706)
                                                                                                                    value_707 = _Cell("propertyNames")
                                                                                                                    _stmt_stack[-1].append(value_707)
                                                                                                                    value_708 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_706, value_707)
                                                                                                                    _stmt_stack[-1].append(value_708)
                                                                                                                    value_709 = _Cell(value_708)
                                                                                                                    _stmt_stack[-1].append(value_709)
                                                                                                                    value_710 = _roots.keep(_Vector([value_709], 1))
                                                                                                                    local_t2p_l240_b2de68daa3_710 = _roots.bind(_Cell(value_710))
                                                                                                                value_712 = _roots.keep(local_t2p_l240_b2de68daa3_710)
                                                                                                                value_713 = value_712
                                                                                                            value_714 = _Cell(value_713)
                                                                                                            _stmt_stack[-1].append(value_714)
                                                                                                            value_715 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_700, value_702, value_704, value_714)
                                                                                                            _stmt_stack[-1].append(value_715)
                                                                                                            value_716 = value_715
                                                                                                        value_681 = value_716
                                                                                                    else:
                                                                                                        value_717 = local_t2p_l236_fe30b3e5b5_676
                                                                                                        value_681 = value_717
                                                                                                    value_718 = _roots.keep(value_681)
                                                                                                return value_718
                                                                                            value_719 = _roots.keep(value_675())
                                                                                            value_720 = _Cell(value_719)
                                                                                            _stmt_stack[-1].append(value_720)
                                                                                            value_721 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_674, value_720)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_722 = local_t2p_l235_26c22d455c_671.get()
                                                                                            _stmt_stack[-1].append(value_722)
                                                                                            value_723 = _Cell(value_722)
                                                                                            _stmt_stack[-1].append(value_723)
                                                                                            value_724 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_723)
                                                                                            _stmt_stack[-1].append(value_724)
                                                                                            value_725 = _Cell(value_724)
                                                                                            _stmt_stack[-1].append(value_725)
                                                                                            value_726 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_725)
                                                                                            if value_726:
                                                                                                def value_727():
                                                                                                    nonlocal local_t2p_l229_5aaa784563_620, local_t2p_l233_e0ea624ee3_656
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            try:
                                                                                                                value_728 = local_t2p_l234_99f8724dff_667.get()
                                                                                                                local_t2p_l241_ea025e53d8_728 = value_728
                                                                                                                _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_728)
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            try:
                                                                                                                value_730 = "propertyNames"
                                                                                                                value_731 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_730,))
                                                                                                                local_t2p_l242_b6edf2537f_731 = value_731
                                                                                                                _roots.scopes[-1].append(local_t2p_l242_b6edf2537f_731)
                                                                                                            finally:
                                                                                                                if _stmt_heap.tables:
                                                                                                                    _stmt_heap.work += 1
                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                        _stmt_heap.collect()
                                                                                                            with _roots.heap.scope_context:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_733 = local_t2p_l235_26c22d455c_671.get()
                                                                                                                    _stmt_stack[-1].append(value_733)
                                                                                                                    value_734 = _Cell(value_733)
                                                                                                                    _stmt_stack[-1].append(value_734)
                                                                                                                    value_735 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_734)
                                                                                                                    _stmt_stack[-1].append(value_735)
                                                                                                                    local_t2p_l243_ca8ea9adc4_735 = value_735
                                                                                                                    _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_735)
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    value_737 = local_t2p_l241_ea025e53d8_728
                                                                                                                    value_738 = _Cell(value_737)
                                                                                                                    _stmt_stack[-1].append(value_738)
                                                                                                                    value_739 = local_t2p_l242_b6edf2537f_731
                                                                                                                    value_740 = _Cell(value_739)
                                                                                                                    _stmt_stack[-1].append(value_740)
                                                                                                                    value_741 = local_t2p_l243_ca8ea9adc4_735
                                                                                                                    value_742 = _Cell(value_741)
                                                                                                                    _stmt_stack[-1].append(value_742)
                                                                                                                    value_743 = _Cell(True)
                                                                                                                    _stmt_stack[-1].append(value_743)
                                                                                                                    value_744 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_738, value_740, value_742, value_743)
                                                                                                                value_745 = local_t2p_l243_ca8ea9adc4_735
                                                                                                                value_746 = value_745
                                                                                                            value_747 = _roots.keep(value_746)
                                                                                                value_727()
                                                                                            else:
                                                                                                pass
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_748 = local_t2p_l232_30d45adcf1_651.get()
                                                                                        _stmt_stack[-1].append(value_748)
                                                                                        value_749 = _Cell(value_748)
                                                                                        _stmt_stack[-1].append(value_749)
                                                                                        value_750 = local_t2p_l233_e0ea624ee3_656
                                                                                        value_751 = value_750 + 1.0
                                                                                        value_752 = _Cell(value_751)
                                                                                        _stmt_stack[-1].append(value_752)
                                                                                        value_753 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_749, value_752)
                                                                                        local_t2p_l233_e0ea624ee3_656 = value_753
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_659:
                                                                        if value_659.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l244_a1c0e986e2_753 = _roots.bind(_Cell(value_659.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_755 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_757():
                                                                                                nonlocal local_t2p_l229_5aaa784563_620, local_t2p_l233_e0ea624ee3_656
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_758 = local_t2p_l232_30d45adcf1_651.get()
                                                                                                    _stmt_stack[-1].append(value_758)
                                                                                                    value_759 = _Cell(value_758)
                                                                                                    _stmt_stack[-1].append(value_759)
                                                                                                    value_760 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_759)
                                                                                            value_757()
                                                                                        except _Thrown as value_756:
                                                                                            if value_756.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l245_2dbae27358_760 = _roots.bind(_Cell(value_756.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_756:
                                                                                        value_755 = value_756
                                                                                    if not isinstance(value_755, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_755):
                                                                                                pass
                                                                                        except BaseException as value_756:
                                                                                            value_755 = value_756
                                                                                    if value_755 is not None:
                                                                                        raise value_755
                                                                                with _roots.heap.statement_context:
                                                                                    value_762 = local_t2p_l244_a1c0e986e2_753.get()
                                                                                    _stmt_stack[-1].append(value_762)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_762, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_659:
                                                                    value_658 = value_659
                                                                if not isinstance(value_658, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_658):
                                                                            with _roots.heap.statement_context:
                                                                                value_763 = local_t2p_l232_30d45adcf1_651.get()
                                                                                _stmt_stack[-1].append(value_763)
                                                                                value_764 = _Cell(value_763)
                                                                                _stmt_stack[-1].append(value_764)
                                                                                value_765 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_764)
                                                                    except BaseException as value_659:
                                                                        value_658 = value_659
                                                                if value_658 is not None:
                                                                    raise value_658
                                            value_627()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_766():
                                                nonlocal local_t2p_l229_5aaa784563_620
                                                _stmt_stack.append([])
                                                try:
                                                    value_767 = local_t2p_l228_6a7fb1bc94_615.get()
                                                    _stmt_stack[-1].append(value_767)
                                                    value_768 = _Cell(value_767)
                                                    _stmt_stack[-1].append(value_768)
                                                    value_769 = local_t2p_l229_5aaa784563_620
                                                    value_770 = value_769 + 1.0
                                                    value_771 = _Cell(value_770)
                                                    _stmt_stack[-1].append(value_771)
                                                    value_772 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_768, value_771)
                                                    local_t2p_l229_5aaa784563_620 = value_772
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_766()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_623:
                                if value_623.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l246_0cb76d6b74_772 = _roots.bind(_Cell(value_623.value))
                                        with _roots.heap.statement_context:
                                            value_774 = None
                                            try:
                                                try:
                                                    def value_776():
                                                        nonlocal local_t2p_l229_5aaa784563_620
                                                        with _roots.heap.statement_context:
                                                            value_777 = local_t2p_l228_6a7fb1bc94_615.get()
                                                            _stmt_stack[-1].append(value_777)
                                                            value_778 = _Cell(value_777)
                                                            _stmt_stack[-1].append(value_778)
                                                            value_779 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_778)
                                                    value_776()
                                                except _Thrown as value_775:
                                                    if value_775.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l247_8ba40fafca_779 = _roots.bind(_Cell(value_775.value))
                                                    else:
                                                        raise
                                            except BaseException as value_775:
                                                value_774 = value_775
                                            if not isinstance(value_774, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_774):
                                                        pass
                                                except BaseException as value_775:
                                                    value_774 = value_775
                                            if value_774 is not None:
                                                raise value_774
                                        _stmt_stack.append([])
                                        try:
                                            value_781 = local_t2p_l246_0cb76d6b74_772.get()
                                            _stmt_stack[-1].append(value_781)
                                            raise _Thrown("_exception_e18b50ad06c684", value_781, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_623:
                            value_622 = value_623
                        if not isinstance(value_622, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_622):
                                    _stmt_stack.append([])
                                    try:
                                        value_782 = local_t2p_l228_6a7fb1bc94_615.get()
                                        _stmt_stack[-1].append(value_782)
                                        value_783 = _Cell(value_782)
                                        _stmt_stack[-1].append(value_783)
                                        value_784 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_783)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_623:
                                value_622 = value_623
                        if value_622 is not None:
                            raise value_622
            _stmt_stack.append([])
            try:
                value_785 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_785)
                raise _Return(value_785)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_674d74a983 = False
def fn____npm_cache_packages_e149b34141797f1bdf_674d74a983(state, local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2, local_t2p_l456_b9221b7e47_3, local_t2p_l457_5c93c63624_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_674d74a983"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_674d74a983, unit_4d89f1d7a209, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_e3a01217c215, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_674d74a983:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_f as unit_e3a01217c215
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_674d74a983 = True
    with state._heap.frame(state, (local_t2p_l453_89415d9cf4_0, local_t2p_l454_5c168e2a85_1, local_t2p_l455_0676711305_2, local_t2p_l456_b9221b7e47_3, local_t2p_l457_5c93c63624_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l456_b9221b7e47_3.get()
                        local_t2p_l458_738c2d6f83_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_8 = "mime"
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        local_t2p_l459_f025a8fe43_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l459_f025a8fe43_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_11 = local_t2p_l456_b9221b7e47_3.get()
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(value_11)
                            _stmt_stack[-1].append(value_12)
                            value_13 = _Cell("mime")
                            _stmt_stack[-1].append(value_13)
                            value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                            _stmt_stack[-1].append(value_14)
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                            if value_16:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_18 = local_t2p_l456_b9221b7e47_3.get()
                                        _stmt_stack[-1].append(value_18)
                                        value_19 = _Cell(value_18)
                                        _stmt_stack[-1].append(value_19)
                                        value_20 = _Cell("mime")
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                                        _stmt_stack[-1].append(value_21)
                                        local_t2p_l460_9b507ad7c4_21 = value_21
                                        _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_21)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_23 = local_t2p_l460_9b507ad7c4_21
                                        value_24 = _Cell(value_23)
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = "filter"
                                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                        _stmt_stack[-1].append(value_26)
                                        value_27 = _Cell(value_26)
                                        _stmt_stack[-1].append(value_27)
                                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                                        _stmt_stack[-1].append(value_28)
                                        local_t2p_l461_2459c399db_28 = value_28
                                        _roots.scopes[-1].append(local_t2p_l461_2459c399db_28)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_30 = local_t2p_l460_9b507ad7c4_21
                                        value_31 = _Cell(value_30)
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = local_t2p_l461_2459c399db_28
                                        value_33 = _Cell(value_32)
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                                        _stmt_stack[-1].append(value_34)
                                        local_t2p_l462_8dbc4a143e_34 = value_34
                                        _roots.scopes[-1].append(local_t2p_l462_8dbc4a143e_34)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_36 = local_t2p_l462_8dbc4a143e_34
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = local_t2p_l460_9b507ad7c4_21
                                    value_39 = _Cell(value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = local_t2p_l461_2459c399db_28
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_42 = _Cell("")
                                            _stmt_stack[-1].append(value_42)
                                            value_43 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_43)
                                            value_44 = _Cell("(m) => mime.includes(m)")
                                            _stmt_stack[-1].append(value_44)
                                            value_45 = _Cell(False)
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(True)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = local_t2p_l457_5c93c63624_4.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            def value_49(capture0):
                                                def invoke(argument1, argument2, argument3, argument4):
                                                    return unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                def clone():
                                                    value_50 = capture0.get()
                                                    value_51 = _storage._copy_e18b50ad06c684(value_50, True)
                                                    value_52 = _Cell(value_51)
                                                    return value_49(value_52)
                                                return _Function(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14, invoke, clone, state._function_code(unit_e3a01217c215.fn____npm_cache_packages_e149b34141797f1bdf_aef0f62f14), (state, capture0,))
                                            value_53 = _roots.keep(value_49(value_48))
                                            value_54 = _Cell(value_53)
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_42, value_43, value_44, value_45, value_46, value_54)
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = _roots.keep(_Vector([value_56], 1))
                                            local_t2p_l463_04970c883d_57 = _roots.bind(_Cell(value_57))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_59 = _roots.keep(local_t2p_l463_04970c883d_57)
                                        value_60 = value_59
                                    value_61 = _Cell(value_60)
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = value_62
                                value_17 = value_63
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_64 = _Vector([], 0)
                                        local_t2p_l464_06b95a23fa_64 = _roots.bind(_Cell(value_64))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_66 = _roots.keep(local_t2p_l464_06b95a23fa_64)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = local_t2p_l457_5c93c63624_4.get()
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _Cell(value_68)
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_67, value_69)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_71 = _roots.keep(local_t2p_l464_06b95a23fa_64)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_17 = value_74
                            local_t2p_l465_674f3ec0aa_74 = value_17
                            _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_74)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_76 = local_t2p_l458_738c2d6f83_6
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l459_f025a8fe43_9
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l465_674f3ec0aa_74
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(True)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_77, value_79, value_81, value_82)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = local_t2p_l465_674f3ec0aa_74
                        value_85 = value_84
                    value_86 = _roots.keep(value_85)
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e300a46346 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e300a46346(state, local_t2p_l621_978a7447ec_0, local_t2p_l622_45ac3b43a3_1, local_t2p_l623_9ee99d117b_2, local_t2p_l624_a8286437f2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e300a46346"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e300a46346, unit_0ff292b212bb, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e300a46346:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e300a46346 = True
    with state._heap.frame(state, (local_t2p_l621_978a7447ec_0, local_t2p_l622_45ac3b43a3_1, local_t2p_l623_9ee99d117b_2, local_t2p_l624_a8286437f2_3,)) as _roots:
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
                                value_5 = state.global____npm_cache_packages_e149b34141797f1bdf_583b399dec.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell("exactPatterns")
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_6, value_7)
                                _stmt_stack[-1].append(value_8)
                                local_t2p_l625_0c37b66775_8 = value_8
                                _roots.scopes[-1].append(local_t2p_l625_0c37b66775_8)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l625_0c37b66775_8
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = "get"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l626_61cc1c48af_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_15)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l625_0c37b66775_8
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l626_61cc1c48af_15
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l627_ec02110cf1_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = local_t2p_l627_ec02110cf1_21
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l625_0c37b66775_8
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l626_61cc1c48af_15
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l624_a8286437f2_3.get()
                                    value_30 = _Cell(value_29)
                                    value_31 = _Vector([value_30], 1)
                                    local_t2p_l628_7e537a3793_31 = _roots.bind(_Cell(value_31))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = _roots.keep(local_t2p_l628_7e537a3793_31)
                                value_34 = value_33
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = value_36
                        local_t2p_l629_84820646ce_37 = value_37
                        _roots.scopes[-1].append(local_t2p_l629_84820646ce_37)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_39 = local_t2p_l629_84820646ce_37
                    value_40 = value_39.tag
                    value_41 = value_40 == 0
                    value_42 = value_41
                    if not value_41:
                        value_43 = local_t2p_l629_84820646ce_37
                        value_44 = value_43.tag
                        value_45 = value_44 == 1
                        value_42 = value_45
                    if value_42:
                        value_47 = local_t2p_l624_a8286437f2_3.get()
                        _stmt_stack[-1].append(value_47)
                        value_46 = value_47
                    else:
                        value_48 = local_t2p_l629_84820646ce_37
                        value_46 = value_48
                    value_49 = _roots.keep(value_46)
                _roots.operands[0].append(value_49)
                return value_49
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c = False
def fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c(state, local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c, unit_3608efc98909, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_e as unit_3608efc98909
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69864e9e9c = True
    with state._heap.frame(state, (local_t2p_l955_ed4038ec66_0, local_t2p_l956_b36f784e82_1, local_t2p_l957_c869e195b8_2, local_t2p_l958_98f1915cd5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l958_98f1915cd5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l955_ed4038ec66_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l956_b36f784e82_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l958_98f1915cd5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3608efc98909.fn____npm_cache_packages_e149b34141797f1bdf_4e9f18fde0(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b = False
def fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b(state, local_t2p_l1006_14395d4aad_0, local_t2p_l1007_cf393ce8a8_1, local_t2p_l1008_bf0a245b94_2, local_t2p_l1009_59750beb02_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b, unit_c5fed1039dd5, unit_f0724bffc3ee
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_a as unit_f0724bffc3ee
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_47ea9bb64b = True
    with state._heap.frame(state, (local_t2p_l1006_14395d4aad_0, local_t2p_l1007_cf393ce8a8_1, local_t2p_l1008_bf0a245b94_2, local_t2p_l1009_59750beb02_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1009_59750beb02_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1006_14395d4aad_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1007_cf393ce8a8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1009_59750beb02_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f0724bffc3ee.fn____npm_cache_packages_e149b34141797f1bdf_27500ef89e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6c9efbfd94 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6c9efbfd94(state, local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2, local_t2p_l1239_e2d518f83b_3, local_t2p_l1240_56958605a0_4, local_t2p_l1241_07ee27cf61_5, local_t2p_l1242_d079ed5c2a_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6c9efbfd94"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c9efbfd94, unit_1cd8e40752bf, unit_232313f05355, unit_5f1acd6a945c, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c9efbfd94:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6c9efbfd94 = True
    with state._heap.frame(state, (local_t2p_l1236_b2972e2f1a_0, local_t2p_l1237_51684aa8a9_1, local_t2p_l1238_cfe46f1cdd_2, local_t2p_l1239_e2d518f83b_3, local_t2p_l1240_56958605a0_4, local_t2p_l1241_07ee27cf61_5, local_t2p_l1242_d079ed5c2a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_9, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l1239_e2d518f83b_3.get()
                        value_17 = _Cell(value_16)
                        value_18 = local_t2p_l1240_56958605a0_4.get()
                        value_19 = _Cell(value_18)
                        value_20 = local_t2p_l1241_07ee27cf61_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l1242_d079ed5c2a_6.get()
                        value_23 = _Cell(value_22)
                        value_24 = "Transforms cannot be represented in JSON Schema"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        value_26 = _Cell(value_25)
                        value_27 = _Vector([value_17, value_19, value_21, value_23, value_26], 5)
                        local_t2p_l1243_5b54c06045_27 = _roots.bind(_Cell(value_27))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l1243_5b54c06045_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("handleUnrepresentable")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_13, value_15, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_35)
                return value_35
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a889a35216 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a889a35216(state, local_t2p_l1395_1bd7a035ca_0, local_t2p_l1396_0bf571c5f2_1, local_t2p_l1397_5bbd5d7212_2, local_t2p_l1398_3ea74f2555_3, local_t2p_l1399_366d1f1bdd_4, local_t2p_l1400_13202c67ed_5, local_t2p_l1401_297f19986d_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a889a35216"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a889a35216, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f26a1ec7ea14, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a889a35216:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_4 as unit_f26a1ec7ea14
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a889a35216 = True
    with state._heap.frame(state, (local_t2p_l1395_1bd7a035ca_0, local_t2p_l1396_0bf571c5f2_1, local_t2p_l1397_5bbd5d7212_2, local_t2p_l1398_3ea74f2555_3, local_t2p_l1399_366d1f1bdd_4, local_t2p_l1400_13202c67ed_5, local_t2p_l1401_297f19986d_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1402_bacab908d2_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1402_bacab908d2_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("isExclusive")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1403_a9d081a42f_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1403_a9d081a42f_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("options")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1404_188807efad_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1404_188807efad_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = local_t2p_l1402_bacab908d2_10
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1398_3ea74f2555_3.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("_zod")
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("def")
                _stmt_stack[-1].append(value_27)
                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_21, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l1403_a9d081a42f_14
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1402_bacab908d2_10
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("inclusive")
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = False
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_40,))
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_39, value_42)
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_46)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = local_t2p_l1404_188807efad_18
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l1402_bacab908d2_10
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell("options")
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l1405_b7bec9590d_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l1405_b7bec9590d_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l1405_b7bec9590d_55
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = "map"
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                        _stmt_stack[-1].append(value_60)
                        value_61 = _Cell(value_60)
                        _stmt_stack[-1].append(value_61)
                        value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_58, value_61)
                        _stmt_stack[-1].append(value_62)
                        local_t2p_l1406_76b3f97177_62 = value_62
                        _roots.scopes[-1].append(local_t2p_l1406_76b3f97177_62)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_64 = local_t2p_l1405_b7bec9590d_55
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = local_t2p_l1406_76b3f97177_62
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_65, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l1407_8ae3dcc2cb_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l1407_8ae3dcc2cb_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_70 = local_t2p_l1407_8ae3dcc2cb_68
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l1405_b7bec9590d_55
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = local_t2p_l1406_76b3f97177_62
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_76 = _Cell("")
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(2.0)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell("(x, i) => processSchema(x, ctx, {\n        ...params,\n        path: [...params.path, isExclusive ? \"oneOf\" : \"anyOf\", i],\n    })")
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(False)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = local_t2p_l1399_366d1f1bdd_4.get()
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = local_t2p_l1401_297f19986d_6.get()
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l1403_a9d081a42f_14
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            def value_87(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_88 = capture0.get()
                                    value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                                    value_90 = _Cell(value_89)
                                    value_91 = capture1.get()
                                    value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                    value_93 = _Cell(value_92)
                                    value_94 = capture2.get()
                                    value_95 = _Cell(value_94)
                                    return value_87(value_90, value_93, value_95)
                                return _Function(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6, invoke, clone, state._function_code(unit_f26a1ec7ea14.fn____npm_cache_packages_e149b34141797f1bdf_fc752874d6), (state, capture0, capture1, capture2,))
                            value_96 = _roots.keep(value_87(value_82, value_84, value_86))
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_76, value_77, value_78, value_79, value_80, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _roots.keep(_Vector([value_99], 1))
                            local_t2p_l1408_9f7670c680_100 = _roots.bind(_Cell(value_100))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l1408_9f7670c680_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_71, value_73, value_75, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_49, value_107)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l1403_a9d081a42f_14
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                if value_113:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_114 = local_t2p_l1400_13202c67ed_5.get()
                                local_t2p_l1409_8ad94046d1_114 = value_114
                                _roots.scopes[-1].append(local_t2p_l1409_8ad94046d1_114)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_116 = "oneOf"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                local_t2p_l1410_94bf5acd57_117 = value_117
                                _roots.scopes[-1].append(local_t2p_l1410_94bf5acd57_117)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l1404_188807efad_18
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    local_t2p_l1411_4909ad9f3c_121 = value_121
                                    _roots.scopes[-1].append(local_t2p_l1411_4909ad9f3c_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_123 = local_t2p_l1409_8ad94046d1_114
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l1410_94bf5acd57_117
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l1411_4909ad9f3c_121
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = _Cell(True)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_124, value_126, value_128, value_129)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_131 = local_t2p_l1411_4909ad9f3c_121
                                value_132 = value_131
                            value_133 = _roots.keep(value_132)
                    except (_Return, _Thrown) as _stmt_error:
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
                            try:
                                value_134 = local_t2p_l1400_13202c67ed_5.get()
                                local_t2p_l1412_ae748a23bd_134 = value_134
                                _roots.scopes[-1].append(local_t2p_l1412_ae748a23bd_134)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_136 = "anyOf"
                                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                local_t2p_l1413_db7f8324f5_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l1413_db7f8324f5_137)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_139 = local_t2p_l1404_188807efad_18
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                                    _stmt_stack[-1].append(value_141)
                                    local_t2p_l1414_bb53569d08_141 = value_141
                                    _roots.scopes[-1].append(local_t2p_l1414_bb53569d08_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_143 = local_t2p_l1412_ae748a23bd_134
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = local_t2p_l1413_db7f8324f5_137
                                    value_146 = _Cell(value_145)
                                    _stmt_stack[-1].append(value_146)
                                    value_147 = local_t2p_l1414_bb53569d08_141
                                    value_148 = _Cell(value_147)
                                    _stmt_stack[-1].append(value_148)
                                    value_149 = _Cell(True)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_144, value_146, value_148, value_149)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_151 = local_t2p_l1414_bb53569d08_141
                                value_152 = value_151
                            value_153 = _roots.keep(value_152)
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_154)
                return value_154
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f59f896b8a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f59f896b8a(state, local_t2p_l1432_f66f0d12da_0, local_t2p_l1433_0edc1c16a8_1, local_t2p_l1434_1598aff987_2, local_t2p_l1435_bc94475ec9_3, local_t2p_l1436_130cf73c22_4, local_t2p_l1437_9a268fad33_5, local_t2p_l1438_abc0c0ef06_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f59f896b8a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f59f896b8a, unit_1cd8e40752bf, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b4c1e60142c7, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f59f896b8a:
        from pcc_npm_zod.units.v4.core import to_json_schema_2660ebdc59 as unit_1cd8e40752bf
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_b as unit_b4c1e60142c7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f59f896b8a = True
    with state._heap.frame(state, (local_t2p_l1432_f66f0d12da_0, local_t2p_l1433_0edc1c16a8_1, local_t2p_l1434_1598aff987_2, local_t2p_l1435_bc94475ec9_3, local_t2p_l1436_130cf73c22_4, local_t2p_l1437_9a268fad33_5, local_t2p_l1438_abc0c0ef06_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1439_1cd52adf1f_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1439_1cd52adf1f_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = _Cell("a")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1440_c582685831_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1440_c582685831_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("b")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1441_1104785d51_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1441_1104785d51_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("isSimpleIntersection")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1442_929abd217e_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1442_929abd217e_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("allOf")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1443_15e02f24ea_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1443_15e02f24ea_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l1439_1cd52adf1f_10
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l1435_bc94475ec9_3.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("_zod")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("def")
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_29, value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l1440_c582685831_14
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("processSchema")
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell("processSchema")
                _stmt_stack[-1].append(value_44)
                value_45 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_42, value_43, value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l1439_1cd52adf1f_10
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("left")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l1436_130cf73c22_4.get()
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_58 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_58)
                                local_t2p_l1444_54e75e0d24_58 = value_58
                                _roots.scopes[-1].append(local_t2p_l1444_54e75e0d24_58)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l1444_54e75e0d24_58
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l1438_abc0c0ef06_6.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_61, value_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_65 = local_t2p_l1444_54e75e0d24_58
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell("path")
                                _stmt_stack[-1].append(value_67)
                                with _roots.heap.scope_context:
                                    try:
                                        value_68 = _Vector([], 0)
                                        local_t2p_l1445_e3624a5e63_68 = _roots.bind(_Cell(value_68))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_70 = _roots.keep(local_t2p_l1445_e3624a5e63_68)
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = local_t2p_l1438_abc0c0ef06_6.get()
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = _Cell("path")
                                        _stmt_stack[-1].append(value_74)
                                        value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                        _stmt_stack[-1].append(value_75)
                                        value_76 = _Cell(value_75)
                                        _stmt_stack[-1].append(value_76)
                                        value_77 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_71, value_76)
                                    with _roots.heap.statement_context:
                                        value_78 = local_t2p_l1445_e3624a5e63_68.get()
                                        _stmt_stack[-1].append(value_78)
                                        value_79 = "allOf"
                                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                        _stmt_stack[-1].append(value_80)
                                        value_81 = value_78.capacity
                                        try:
                                            value_78.cells.append(_Cell(value_80))
                                            value_82 = len(value_78.cells)
                                            value_78.capacity = value_81 if value_82 <= value_81 else max(value_82, max(1, value_81 * 2))
                                            if value_78.capacity != value_81:
                                                value_78.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_83 = local_t2p_l1445_e3624a5e63_68.get()
                                        _stmt_stack[-1].append(value_83)
                                        value_84 = 0.0
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = value_83.capacity
                                        try:
                                            value_83.cells.append(_Cell(value_85))
                                            value_87 = len(value_83.cells)
                                            value_83.capacity = value_86 if value_87 <= value_86 else max(value_87, max(1, value_86 * 2))
                                            if value_83.capacity != value_86:
                                                value_83.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_88 = _roots.keep(local_t2p_l1445_e3624a5e63_68)
                                    value_89 = value_88
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_66, value_67, value_92)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_94 = local_t2p_l1444_54e75e0d24_58
                            value_95 = value_94
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _roots.keep(_Vector([value_55, value_57, value_96], 3))
                        local_t2p_l1446_00fdbe6111_97 = _roots.bind(_Cell(value_97))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_99 = _roots.keep(local_t2p_l1446_00fdbe6111_97)
                    value_100 = value_99
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell("processSchema")
                _stmt_stack[-1].append(value_102)
                value_103 = _Cell(True)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_46, value_48, value_101, value_102, value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_105)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_107 = local_t2p_l1441_1104785d51_18
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = state.global____npm_cache_packages_e149b34141797f1bdf_9f9ee1bdbc.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell("processSchema")
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell("processSchema")
                _stmt_stack[-1].append(value_112)
                value_113 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_110, value_111, value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_117 = local_t2p_l1439_1cd52adf1f_10
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell("right")
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_120, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = local_t2p_l1436_130cf73c22_4.get()
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_126 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_126)
                                local_t2p_l1447_d40dc0db3a_126 = value_126
                                _roots.scopes[-1].append(local_t2p_l1447_d40dc0db3a_126)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_128 = local_t2p_l1447_d40dc0db3a_126
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = local_t2p_l1438_abc0c0ef06_6.get()
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_129, value_131)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l1447_d40dc0db3a_126
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("path")
                                _stmt_stack[-1].append(value_135)
                                with _roots.heap.scope_context:
                                    try:
                                        value_136 = _Vector([], 0)
                                        local_t2p_l1448_57f6fbc394_136 = _roots.bind(_Cell(value_136))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_138 = _roots.keep(local_t2p_l1448_57f6fbc394_136)
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = local_t2p_l1438_abc0c0ef06_6.get()
                                        _stmt_stack[-1].append(value_140)
                                        value_141 = _Cell(value_140)
                                        _stmt_stack[-1].append(value_141)
                                        value_142 = _Cell("path")
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_141, value_142)
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_139, value_144)
                                    with _roots.heap.statement_context:
                                        value_146 = local_t2p_l1448_57f6fbc394_136.get()
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = "allOf"
                                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = value_146.capacity
                                        try:
                                            value_146.cells.append(_Cell(value_148))
                                            value_150 = len(value_146.cells)
                                            value_146.capacity = value_149 if value_150 <= value_149 else max(value_150, max(1, value_149 * 2))
                                            if value_146.capacity != value_149:
                                                value_146.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    with _roots.heap.statement_context:
                                        value_151 = local_t2p_l1448_57f6fbc394_136.get()
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = 1.0
                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_152,))
                                        _stmt_stack[-1].append(value_153)
                                        value_154 = value_151.capacity
                                        try:
                                            value_151.cells.append(_Cell(value_153))
                                            value_155 = len(value_151.cells)
                                            value_151.capacity = value_154 if value_155 <= value_154 else max(value_155, max(1, value_154 * 2))
                                            if value_151.capacity != value_154:
                                                value_151.owner = object()
                                        except (MemoryError, OverflowError):
                                            raise PortableFault(1, None)
                                    value_156 = _roots.keep(local_t2p_l1448_57f6fbc394_136)
                                    value_157 = value_156
                                value_158 = _Cell(value_157)
                                _stmt_stack[-1].append(value_158)
                                value_159 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = _Cell(value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_134, value_135, value_160)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_162 = local_t2p_l1447_d40dc0db3a_126
                            value_163 = value_162
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _roots.keep(_Vector([value_123, value_125, value_164], 3))
                        local_t2p_l1449_bccc8241d6_165 = _roots.bind(_Cell(value_165))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_167 = _roots.keep(local_t2p_l1449_bccc8241d6_165)
                    value_168 = value_167
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("processSchema")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(True)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_114, value_116, value_169, value_170, value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = _Cell(value_172)
                _stmt_stack[-1].append(value_173)
                value_174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_173)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_175 = local_t2p_l1442_929abd217e_22
                value_176 = _Cell(value_175)
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell("isSimpleIntersection")
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell(1.0)
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell("(val) => \"allOf\" in val && Object.keys(val).length === 1")
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(False)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(True)
                _stmt_stack[-1].append(value_181)
                def value_182():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_182()
                    return _Function(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21, invoke, clone, state._function_code(unit_b4c1e60142c7.fn____npm_cache_packages_e149b34141797f1bdf_036b3bbc21), (state, ))
                value_183 = _roots.keep(value_182())
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_177, value_178, value_179, value_180, value_181, value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_176, value_186)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_188 = local_t2p_l1443_15e02f24ea_26
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                with _roots.heap.scope_context:
                    try:
                        value_190 = _Vector([], 0)
                        local_t2p_l1450_b5967a632e_190 = _roots.bind(_Cell(value_190))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_192 = _roots.keep(local_t2p_l1450_b5967a632e_190)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = local_t2p_l1442_929abd217e_22
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_200 = local_t2p_l1440_c582685831_14
                                value_201 = _Cell(value_200)
                                _stmt_stack[-1].append(value_201)
                                value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                                _stmt_stack[-1].append(value_202)
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = _roots.keep(_Vector([value_203], 1))
                                local_t2p_l1451_1d76c18c75_204 = _roots.bind(_Cell(value_204))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_206 = _roots.keep(local_t2p_l1451_1d76c18c75_204)
                            value_207 = value_206
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = _Cell("isSimpleIntersection")
                        _stmt_stack[-1].append(value_209)
                        value_210 = _Cell(True)
                        _stmt_stack[-1].append(value_210)
                        value_211 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_197, value_199, value_208, value_209, value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_212)
                        if value_213:
                            value_215 = local_t2p_l1440_c582685831_14
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = _Cell("allOf")
                            _stmt_stack[-1].append(value_219)
                            value_220 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_218, value_219)
                            _stmt_stack[-1].append(value_220)
                            value_214 = value_220
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_221 = local_t2p_l1440_c582685831_14
                                    value_222 = _Cell(value_221)
                                    _stmt_stack[-1].append(value_222)
                                    value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = _roots.keep(_Vector([value_224], 1))
                                    local_t2p_l1452_e5cf3b933a_225 = _roots.bind(_Cell(value_225))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_227 = _roots.keep(local_t2p_l1452_e5cf3b933a_225)
                                value_228 = value_227
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_229)
                            _stmt_stack[-1].append(value_230)
                            value_214 = value_230
                        value_231 = _Cell(value_214)
                        _stmt_stack[-1].append(value_231)
                        value_232 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_193, value_231)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_233 = _roots.keep(local_t2p_l1450_b5967a632e_190)
                        value_234 = _Cell(value_233)
                        _stmt_stack[-1].append(value_234)
                        value_235 = local_t2p_l1442_929abd217e_22
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = _Cell(value_237)
                        _stmt_stack[-1].append(value_238)
                        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_241 = local_t2p_l1441_1104785d51_18
                                value_242 = _Cell(value_241)
                                _stmt_stack[-1].append(value_242)
                                value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                                _stmt_stack[-1].append(value_243)
                                value_244 = _Cell(value_243)
                                _stmt_stack[-1].append(value_244)
                                value_245 = _roots.keep(_Vector([value_244], 1))
                                local_t2p_l1453_f235627b99_245 = _roots.bind(_Cell(value_245))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_247 = _roots.keep(local_t2p_l1453_f235627b99_245)
                            value_248 = value_247
                        value_249 = _Cell(value_248)
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell("isSimpleIntersection")
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(True)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_238, value_240, value_249, value_250, value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_253)
                        if value_254:
                            value_256 = local_t2p_l1441_1104785d51_18
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = _Cell("allOf")
                            _stmt_stack[-1].append(value_260)
                            value_261 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_259, value_260)
                            _stmt_stack[-1].append(value_261)
                            value_255 = value_261
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_262 = local_t2p_l1441_1104785d51_18
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell(value_264)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _roots.keep(_Vector([value_265], 1))
                                    local_t2p_l1454_ea662182fb_266 = _roots.bind(_Cell(value_266))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_268 = _roots.keep(local_t2p_l1454_ea662182fb_266)
                                value_269 = value_268
                            value_270 = _Cell(value_269)
                            _stmt_stack[-1].append(value_270)
                            value_271 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_270)
                            _stmt_stack[-1].append(value_271)
                            value_255 = value_271
                        value_272 = _Cell(value_255)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_234, value_272)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_274 = _roots.keep(local_t2p_l1450_b5967a632e_190)
                    value_275 = value_274
                value_276 = _Cell(value_275)
                _stmt_stack[-1].append(value_276)
                value_277 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_276)
                _stmt_stack[-1].append(value_277)
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_189, value_278)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_280 = local_t2p_l1437_9a268fad33_5.get()
                        local_t2p_l1455_12aa55b642_280 = value_280
                        _roots.scopes[-1].append(local_t2p_l1455_12aa55b642_280)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_282 = "allOf"
                        value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                        local_t2p_l1456_c9ca9afa10_283 = value_283
                        _roots.scopes[-1].append(local_t2p_l1456_c9ca9afa10_283)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_285 = local_t2p_l1443_15e02f24ea_26
                            value_286 = _Cell(value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_286)
                            _stmt_stack[-1].append(value_287)
                            local_t2p_l1457_fed9838c88_287 = value_287
                            _roots.scopes[-1].append(local_t2p_l1457_fed9838c88_287)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_289 = local_t2p_l1455_12aa55b642_280
                            value_290 = _Cell(value_289)
                            _stmt_stack[-1].append(value_290)
                            value_291 = local_t2p_l1456_c9ca9afa10_283
                            value_292 = _Cell(value_291)
                            _stmt_stack[-1].append(value_292)
                            value_293 = local_t2p_l1457_fed9838c88_287
                            value_294 = _Cell(value_293)
                            _stmt_stack[-1].append(value_294)
                            value_295 = _Cell(True)
                            _stmt_stack[-1].append(value_295)
                            value_296 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_290, value_292, value_294, value_295)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_297 = local_t2p_l1457_fed9838c88_287
                        value_298 = value_297
                    value_299 = _roots.keep(value_298)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_300 = local_t2p_l1436_130cf73c22_4.get()
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell("intersections")
                        _stmt_stack[-1].append(value_302)
                        value_303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_301, value_302)
                        _stmt_stack[-1].append(value_303)
                        local_t2p_l1458_85e10000f8_303 = value_303
                        _roots.scopes[-1].append(local_t2p_l1458_85e10000f8_303)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_305 = local_t2p_l1458_85e10000f8_303
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = "push"
                        value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_307,))
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_306, value_309)
                        _stmt_stack[-1].append(value_310)
                        local_t2p_l1459_5bea5bb229_310 = value_310
                        _roots.scopes[-1].append(local_t2p_l1459_5bea5bb229_310)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_312 = local_t2p_l1458_85e10000f8_303
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = local_t2p_l1459_5bea5bb229_310
                        value_315 = _Cell(value_314)
                        _stmt_stack[-1].append(value_315)
                        value_316 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_313, value_315)
                        _stmt_stack[-1].append(value_316)
                        local_t2p_l1460_7bb92ece33_316 = value_316
                        _roots.scopes[-1].append(local_t2p_l1460_7bb92ece33_316)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_318 = local_t2p_l1460_7bb92ece33_316
                    value_319 = _Cell(value_318)
                    _stmt_stack[-1].append(value_319)
                    value_320 = local_t2p_l1458_85e10000f8_303
                    value_321 = _Cell(value_320)
                    _stmt_stack[-1].append(value_321)
                    value_322 = local_t2p_l1459_5bea5bb229_310
                    value_323 = _Cell(value_322)
                    _stmt_stack[-1].append(value_323)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_324 = local_t2p_l1443_15e02f24ea_26
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = _roots.keep(_Vector([value_327], 1))
                            local_t2p_l1461_aebc4dd60f_328 = _roots.bind(_Cell(value_328))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_330 = _roots.keep(local_t2p_l1461_aebc4dd60f_328)
                        value_331 = value_330
                    value_332 = _Cell(value_331)
                    _stmt_stack[-1].append(value_332)
                    value_333 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_319, value_321, value_323, value_332)
                    _stmt_stack[-1].append(value_333)
                    value_334 = value_333
            except (_Return, _Thrown) as _stmt_error:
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
                value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_335)
                return value_335
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e = False
def fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e(state, local_t2p_l1603_f1dcd035a8_0, local_t2p_l1604_f70011fe1b_1, local_t2p_l1605_60750d9a57_2, local_t2p_l1606_9baef8b129_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e, unit_232313f05355, unit_978244ecfe9e, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d0fd3ea53e = True
    with state._heap.frame(state, (local_t2p_l1603_f1dcd035a8_0, local_t2p_l1604_f70011fe1b_1, local_t2p_l1605_60750d9a57_2, local_t2p_l1606_9baef8b129_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1606_9baef8b129_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = "number"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_6, value_9)
                        value_11 = value_10
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l1607_c66fa577de_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l1607_c66fa577de_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_14 = local_t2p_l1607_c66fa577de_12
                    value_15 = _Cell(value_14)
                    _stmt_stack[-1].append(value_15)
                    value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                    if value_16:
                        value_18 = local_t2p_l1607_c66fa577de_12
                        value_17 = value_18
                    else:
                        value_19 = local_t2p_l1606_9baef8b129_3.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = "integer"
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_20, value_23)
                        value_25 = value_24
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_17 = value_26
                    value_27 = _roots.keep(value_17)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796(state, local_t2p_l1643_d4ad2a95d2_0, local_t2p_l1644_911c238d9f_1, local_t2p_l1645_351ce8d156_2, local_t2p_l1646_078e8ba391_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796, unit_232313f05355, unit_978244ecfe9e, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b6dd8c6796 = True
    with state._heap.frame(state, (local_t2p_l1643_d4ad2a95d2_0, local_t2p_l1644_911c238d9f_1, local_t2p_l1645_351ce8d156_2, local_t2p_l1646_078e8ba391_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l1646_078e8ba391_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                        value_8 = value_7
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "string"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1647_caa9f391ae_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1647_caa9f391ae_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l1647_caa9f391ae_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                    if value_20:
                        value_22 = local_t2p_l1647_caa9f391ae_16
                        value_21 = value_22
                    else:
                        value_23 = local_t2p_l1646_078e8ba391_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "number"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_28, value_31)
                        value_33 = value_32
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_21 = value_34
                    value_35 = _roots.keep(value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215(state, local_t2p_l1795_d9fa071600_0, local_t2p_l1796_098da13589_1, local_t2p_l1797_583abe6cce_2, local_t2p_l1798_f92d3c0738_3, local_t2p_l1799_9a9d270da1_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215, unit_c5fed1039dd5, unit_d7b99a5941fd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_d as unit_d7b99a5941fd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1ef5fde215 = True
    with state._heap.frame(state, (local_t2p_l1795_d9fa071600_0, local_t2p_l1796_098da13589_1, local_t2p_l1797_583abe6cce_2, local_t2p_l1798_f92d3c0738_3, local_t2p_l1799_9a9d270da1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1795_d9fa071600_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1799_9a9d270da1_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1796_098da13589_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1797_583abe6cce_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1799_9a9d270da1_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1799_9a9d270da1_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d7b99a5941fd.fn____npm_cache_packages_e149b34141797f1bdf_4ead4306e2(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21(state, local_t2p_l1800_9f6d11f8b0_0, local_t2p_l1801_9eb8df6596_1, local_t2p_l1802_17c11b5b6a_2, local_t2p_l1803_f4c2f3757b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21, unit_2e1e15b8e991, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21:
        from pcc_npm_zod.units.v4.core.json_schema_processors_4f9652e92f.functions import part_6 as unit_2e1e15b8e991
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f56464f21 = True
    with state._heap.frame(state, (local_t2p_l1800_9f6d11f8b0_0, local_t2p_l1801_9eb8df6596_1, local_t2p_l1802_17c11b5b6a_2, local_t2p_l1803_f4c2f3757b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1801_9eb8df6596_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1803_f4c2f3757b_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1800_9f6d11f8b0_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1803_f4c2f3757b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1803_f4c2f3757b_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1803_f4c2f3757b_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1803_f4c2f3757b_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1803_f4c2f3757b_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_2e1e15b8e991.fn____npm_cache_packages_e149b34141797f1bdf_31b50241dd(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbe0cdbfd0 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8225db21cb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d, unit_0ff292b212bb
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d:
        from pcc_npm_zod.units.v4.core import json_schema_processors_4f9652e92f as unit_0ff292b212bb
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec36856c9d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_02310a441e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ce1ceb16b6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ce1ceb16b6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ce1ceb16b6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce1ceb16b6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce1ceb16b6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ce1ceb16b6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("maxContributor")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_743543d79c = False
def fn____npm_cache_packages_e149b34141797f1bdf_743543d79c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_743543d79c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_743543d79c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_743543d79c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_743543d79c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("setProcessor")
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
