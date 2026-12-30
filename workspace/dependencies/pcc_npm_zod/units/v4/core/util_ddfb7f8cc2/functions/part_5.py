# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f = False
def fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f(state, local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7c34eecf3f = True
    with state._heap.frame(state, (local_t2p_l139_5521bc3a57_0, local_t2p_l140_e536a2cffc_1, local_t2p_l141_870182163f_2, local_t2p_l142_7614050236_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = _Cell("Object")
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(True)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_5, value_6)
                        _stmt_stack[-1].append(value_7)
                        local_t2p_l143_6d81c35155_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l143_6d81c35155_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l143_6d81c35155_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "create"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l144_afba9a0f90_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l143_6d81c35155_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l144_afba9a0f90_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l145_0cd52f4c23_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l145_0cd52f4c23_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l143_6d81c35155_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l144_afba9a0f90_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_28 = _Cell("Object")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = _Cell(True)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_28, value_29)
                                    _stmt_stack[-1].append(value_30)
                                    local_t2p_l146_e0c98ecf34_30 = value_30
                                    _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_30)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_32 = local_t2p_l146_e0c98ecf34_30
                                    value_33 = _Cell(value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = "getPrototypeOf"
                                    value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_33, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l147_f90dc91665_37 = value_37
                                    _roots.scopes[-1].append(local_t2p_l147_f90dc91665_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_39 = local_t2p_l146_e0c98ecf34_30
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = local_t2p_l147_f90dc91665_37
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_40, value_42)
                                    _stmt_stack[-1].append(value_43)
                                    local_t2p_l148_6d4368a803_43 = value_43
                                    _roots.scopes[-1].append(local_t2p_l148_6d4368a803_43)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_45 = local_t2p_l148_6d4368a803_43
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l146_e0c98ecf34_30
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = local_t2p_l147_f90dc91665_37
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                with _roots.heap.scope_context:
                                    try:
                                        value_51 = local_t2p_l142_7614050236_3.get()
                                        value_52 = _Cell(value_51)
                                        value_53 = _Vector([value_52], 1)
                                        local_t2p_l149_a3697c3e83_53 = _roots.bind(_Cell(value_53))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_55 = _roots.keep(local_t2p_l149_a3697c3e83_53)
                                    value_56 = value_55
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_46, value_48, value_50, value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = value_58
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_61 = _Cell("Object")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = _Cell(True)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_61, value_62)
                                    _stmt_stack[-1].append(value_63)
                                    local_t2p_l150_e87f8ce08f_63 = value_63
                                    _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_63)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_65 = local_t2p_l150_e87f8ce08f_63
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = "getOwnPropertyDescriptors"
                                    value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    local_t2p_l151_9fc4f6207a_70 = value_70
                                    _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_70)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_72 = local_t2p_l150_e87f8ce08f_63
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = local_t2p_l151_9fc4f6207a_70
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                                    _stmt_stack[-1].append(value_76)
                                    local_t2p_l152_3241db987f_76 = value_76
                                    _roots.scopes[-1].append(local_t2p_l152_3241db987f_76)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_78 = local_t2p_l152_3241db987f_76
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l150_e87f8ce08f_63
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l151_9fc4f6207a_70
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                with _roots.heap.scope_context:
                                    try:
                                        value_84 = local_t2p_l142_7614050236_3.get()
                                        value_85 = _Cell(value_84)
                                        value_86 = _Vector([value_85], 1)
                                        local_t2p_l153_32630c5be0_86 = _roots.bind(_Cell(value_86))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_88 = _roots.keep(local_t2p_l153_32630c5be0_86)
                                    value_89 = value_88
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = value_91
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _roots.keep(_Vector([value_60, value_93], 2))
                            local_t2p_l154_d6377fcd0c_94 = _roots.bind(_Cell(value_94))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_96 = _roots.keep(local_t2p_l154_d6377fcd0c_94)
                        value_97 = value_96
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = value_99
                _roots.operands[0].append(value_100)
                return value_100
            except (_Return, _Thrown) as _stmt_error:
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
                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_101)
                return value_101
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5(state, local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5, unit_232313f05355, unit_377699ecef4b, unit_4d89f1d7a209, unit_71a4a3d5067f, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a4969f2b5aad, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7f56ec00e5 = True
    with state._heap.frame(state, (local_t2p_l226_6c9e9c148d_0, local_t2p_l227_2d4d13c241_1, local_t2p_l228_6a7fb1bc94_2, local_t2p_l229_5aaa784563_3, local_t2p_l230_8e22a7c75d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_6 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell(True)
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                                _stmt_stack[-1].append(value_8)
                                local_t2p_l231_a364d5672e_8 = value_8
                                _roots.scopes[-1].append(local_t2p_l231_a364d5672e_8)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_10 = local_t2p_l231_a364d5672e_8
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = "ownKeys"
                                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l232_30d45adcf1_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l232_30d45adcf1_15)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l231_a364d5672e_8
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = local_t2p_l232_30d45adcf1_15
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                                _stmt_stack[-1].append(value_21)
                                local_t2p_l233_e0ea624ee3_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l233_e0ea624ee3_21)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = local_t2p_l233_e0ea624ee3_21
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l231_a364d5672e_8
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            value_27 = local_t2p_l232_30d45adcf1_15
                            value_28 = _Cell(value_27)
                            _stmt_stack[-1].append(value_28)
                            with _roots.heap.scope_context:
                                try:
                                    value_29 = local_t2p_l230_8e22a7c75d_4.get()
                                    value_30 = _Cell(value_29)
                                    value_31 = _Vector([value_30], 1)
                                    local_t2p_l234_99f8724dff_31 = _roots.bind(_Cell(value_31))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_33 = _roots.keep(local_t2p_l234_99f8724dff_31)
                                value_34 = value_33
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = value_36
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l235_26c22d455c_39 = _roots.bind(_Cell(value_39))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l235_26c22d455c_39.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(0.0)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_42, value_43)
                        local_t2p_l236_fe30b3e5b5_44 = value_44
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_48 = local_t2p_l236_fe30b3e5b5_44
                                            value_49 = value_48 >= 0.0
                                            value_50 = value_49
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_50:
                                            break
                                        try:
                                            def value_51():
                                                nonlocal local_t2p_l236_fe30b3e5b5_44
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_52 = local_t2p_l235_26c22d455c_39.get()
                                                        _stmt_stack[-1].append(value_52)
                                                        value_53 = _Cell(value_52)
                                                        _stmt_stack[-1].append(value_53)
                                                        value_54 = local_t2p_l236_fe30b3e5b5_44
                                                        value_55 = _Cell(value_54)
                                                        _stmt_stack[-1].append(value_55)
                                                        value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_53, value_55)
                                                        _stmt_stack[-1].append(value_56)
                                                        local_t2p_l237_c486ecb3d7_56 = value_56
                                                        _roots.scopes[-1].append(local_t2p_l237_c486ecb3d7_56)
                                                    with _roots.heap.statement_context:
                                                        value_58 = _Cell("desc")
                                                        _stmt_stack[-1].append(value_58)
                                                        value_59 = _Cell(False)
                                                        _stmt_stack[-1].append(value_59)
                                                        value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_58, value_59)
                                                        _stmt_stack[-1].append(value_60)
                                                        local_t2p_l238_82cc8a8f4f_60 = value_60
                                                        _roots.scopes[-1].append(local_t2p_l238_82cc8a8f4f_60)
                                                    with _roots.heap.statement_context:
                                                        value_62 = local_t2p_l238_82cc8a8f4f_60
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_64 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_64)
                                                                value_65 = _Cell(True)
                                                                _stmt_stack[-1].append(value_65)
                                                                value_66 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_64, value_65)
                                                                _stmt_stack[-1].append(value_66)
                                                                local_t2p_l239_4a1fc9c484_66 = value_66
                                                                _roots.scopes[-1].append(local_t2p_l239_4a1fc9c484_66)
                                                            with _roots.heap.statement_context:
                                                                value_68 = local_t2p_l239_4a1fc9c484_66
                                                                value_69 = _Cell(value_68)
                                                                _stmt_stack[-1].append(value_69)
                                                                value_70 = "getOwnPropertyDescriptor"
                                                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = _Cell(value_71)
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_69, value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                local_t2p_l240_b2de68daa3_73 = value_73
                                                                _roots.scopes[-1].append(local_t2p_l240_b2de68daa3_73)
                                                            with _roots.heap.statement_context:
                                                                value_75 = local_t2p_l239_4a1fc9c484_66
                                                                value_76 = _Cell(value_75)
                                                                _stmt_stack[-1].append(value_76)
                                                                value_77 = local_t2p_l240_b2de68daa3_73
                                                                value_78 = _Cell(value_77)
                                                                _stmt_stack[-1].append(value_78)
                                                                value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_76, value_78)
                                                                _stmt_stack[-1].append(value_79)
                                                                local_t2p_l241_ea025e53d8_79 = value_79
                                                                _roots.scopes[-1].append(local_t2p_l241_ea025e53d8_79)
                                                            value_81 = local_t2p_l241_ea025e53d8_79
                                                            value_82 = _Cell(value_81)
                                                            _stmt_stack[-1].append(value_82)
                                                            value_83 = local_t2p_l239_4a1fc9c484_66
                                                            value_84 = _Cell(value_83)
                                                            _stmt_stack[-1].append(value_84)
                                                            value_85 = local_t2p_l240_b2de68daa3_73
                                                            value_86 = _Cell(value_85)
                                                            _stmt_stack[-1].append(value_86)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_87 = local_t2p_l230_8e22a7c75d_4.get()
                                                                    value_88 = _Cell(value_87)
                                                                    value_89 = local_t2p_l237_c486ecb3d7_56
                                                                    value_90 = _Cell(value_89)
                                                                    value_91 = _Vector([value_88, value_90], 2)
                                                                    local_t2p_l242_b6edf2537f_91 = _roots.bind(_Cell(value_91))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_93 = _roots.keep(local_t2p_l242_b6edf2537f_91)
                                                                value_94 = value_93
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_82, value_84, value_86, value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = value_96
                                                        value_98 = _Cell(value_97)
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_63, value_98)
                                                    with _roots.heap.statement_context:
                                                        value_100 = local_t2p_l238_82cc8a8f4f_60
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_101)
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(value_102)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = _Cell("enumerable")
                                                        _stmt_stack[-1].append(value_104)
                                                        value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                                                        value_108 = not (value_107)
                                                        value_109 = value_108
                                                        value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(value_110)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                                                        if value_112:
                                                            with _roots.heap.statement_context:
                                                                raise _Continue()
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_113 = local_t2p_l238_82cc8a8f4f_60
                                                        value_114 = _Cell(value_113)
                                                        _stmt_stack[-1].append(value_114)
                                                        value_115 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = _Cell(value_115)
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell("get")
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_119)
                                                        if value_120:
                                                            with _roots.heap.statement_context:
                                                                value_121 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:4430")
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = _Cell("deferProp")
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = _Cell(3.0)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell("function deferProp(target, key, getter) {\n    Object.defineProperty(target, key, {\n        get() {\n            const value = getter();\n            assignProp(this, key, value);\n            return value;\n        },\n        enumerable: true,\n        configurable: true,\n    });\n}")
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = _Cell(True)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(True)
                                                                _stmt_stack[-1].append(value_126)
                                                                def value_127():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_127()
                                                                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_11f50ee403), (state, ))
                                                                value_128 = _roots.keep(value_127())
                                                                value_129 = _Cell(value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_121, value_122, value_123, value_124, value_125, value_126, value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = _Cell(value_130)
                                                                _stmt_stack[-1].append(value_131)
                                                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = _Cell(value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_134 = local_t2p_l229_5aaa784563_3.get()
                                                                        _stmt_stack[-1].append(value_134)
                                                                        value_135 = _Cell(value_134)
                                                                        _stmt_stack[-1].append(value_135)
                                                                        value_136 = local_t2p_l237_c486ecb3d7_56
                                                                        value_137 = _Cell(value_136)
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = _Cell("")
                                                                        _stmt_stack[-1].append(value_138)
                                                                        value_139 = _Cell(0.0)
                                                                        _stmt_stack[-1].append(value_139)
                                                                        value_140 = _Cell("() => source[key]")
                                                                        _stmt_stack[-1].append(value_140)
                                                                        value_141 = _Cell(False)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_142)
                                                                        value_143 = local_t2p_l230_8e22a7c75d_4.get()
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = _Cell(value_143)
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = local_t2p_l237_c486ecb3d7_56
                                                                        value_146 = _Cell(value_145)
                                                                        _stmt_stack[-1].append(value_146)
                                                                        def value_147(capture0, capture1):
                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                            def clone():
                                                                                value_148 = capture0.get()
                                                                                value_149 = _storage._copy_e18b50ad06c684(value_148, True)
                                                                                value_150 = _Cell(value_149)
                                                                                value_151 = capture1.get()
                                                                                value_152 = _storage._copy_e18b50ad06c684(value_151, True)
                                                                                value_153 = _Cell(value_152)
                                                                                return value_147(value_150, value_153)
                                                                            return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_cf8e7bcf1e), (state, capture0, capture1,))
                                                                        value_154 = _roots.keep(value_147(value_144, value_146))
                                                                        value_155 = _Cell(value_154)
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_138, value_139, value_140, value_141, value_142, value_155)
                                                                        _stmt_stack[-1].append(value_156)
                                                                        value_157 = _Cell(value_156)
                                                                        _stmt_stack[-1].append(value_157)
                                                                        value_158 = _roots.keep(_Vector([value_135, value_137, value_157], 3))
                                                                        local_t2p_l243_ca8ea9adc4_158 = _roots.bind(_Cell(value_158))
                                                                    value_160 = _roots.keep(local_t2p_l243_ca8ea9adc4_158)
                                                                    value_161 = value_160
                                                                value_162 = _Cell(value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = _Cell("deferProp")
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = _Cell(True)
                                                                _stmt_stack[-1].append(value_164)
                                                                value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_131, value_133, value_162, value_163, value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_166 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:5021")
                                                                _stmt_stack[-1].append(value_166)
                                                                value_167 = _Cell("putProp")
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = _Cell(3.0)
                                                                _stmt_stack[-1].append(value_168)
                                                                value_169 = _Cell("function putProp(target, key, value) {\n    if (key in target)\n        assignProp(target, key, value);\n    else\n        target[key] = value;\n}")
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = _Cell(True)
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = _Cell(True)
                                                                _stmt_stack[-1].append(value_171)
                                                                def value_172():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_172()
                                                                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8), (state, ))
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
                                                                    with _roots.heap.statement_context:
                                                                        value_179 = local_t2p_l229_5aaa784563_3.get()
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = _Cell(value_179)
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = local_t2p_l237_c486ecb3d7_56
                                                                        value_182 = _Cell(value_181)
                                                                        _stmt_stack[-1].append(value_182)
                                                                        value_183 = local_t2p_l238_82cc8a8f4f_60
                                                                        value_184 = _Cell(value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                                                                        _stmt_stack[-1].append(value_185)
                                                                        value_186 = _Cell(value_185)
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = _Cell("value")
                                                                        _stmt_stack[-1].append(value_187)
                                                                        value_188 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_186, value_187)
                                                                        _stmt_stack[-1].append(value_188)
                                                                        value_189 = _Cell(value_188)
                                                                        _stmt_stack[-1].append(value_189)
                                                                        value_190 = _roots.keep(_Vector([value_180, value_182, value_189], 3))
                                                                        local_t2p_l244_a1c0e986e2_190 = _roots.bind(_Cell(value_190))
                                                                    value_192 = _roots.keep(local_t2p_l244_a1c0e986e2_190)
                                                                    value_193 = value_192
                                                                value_194 = _Cell(value_193)
                                                                _stmt_stack[-1].append(value_194)
                                                                value_195 = _Cell("putProp")
                                                                _stmt_stack[-1].append(value_195)
                                                                value_196 = _Cell(True)
                                                                _stmt_stack[-1].append(value_196)
                                                                value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_176, value_178, value_194, value_195, value_196)
                                                                _stmt_stack[-1].append(value_197)
                                            value_51()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_198():
                                                nonlocal local_t2p_l236_fe30b3e5b5_44
                                                _stmt_stack.append([])
                                                try:
                                                    value_199 = local_t2p_l235_26c22d455c_39.get()
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l236_fe30b3e5b5_44
                                                    value_202 = value_201 + 1.0
                                                    value_203 = _Cell(value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_200, value_203)
                                                    local_t2p_l236_fe30b3e5b5_44 = value_204
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_198()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_47:
                                if value_47.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l245_2dbae27358_204 = _roots.bind(_Cell(value_47.value))
                                        with _roots.heap.statement_context:
                                            value_206 = None
                                            try:
                                                try:
                                                    def value_208():
                                                        nonlocal local_t2p_l236_fe30b3e5b5_44
                                                        with _roots.heap.statement_context:
                                                            value_209 = local_t2p_l235_26c22d455c_39.get()
                                                            _stmt_stack[-1].append(value_209)
                                                            value_210 = _Cell(value_209)
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_210)
                                                    value_208()
                                                except _Thrown as value_207:
                                                    if value_207.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l246_0cb76d6b74_211 = _roots.bind(_Cell(value_207.value))
                                                    else:
                                                        raise
                                            except BaseException as value_207:
                                                value_206 = value_207
                                            if not isinstance(value_206, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_206):
                                                        pass
                                                except BaseException as value_207:
                                                    value_206 = value_207
                                            if value_206 is not None:
                                                raise value_206
                                        _stmt_stack.append([])
                                        try:
                                            value_213 = local_t2p_l245_2dbae27358_204.get()
                                            _stmt_stack[-1].append(value_213)
                                            raise _Thrown("_exception_e18b50ad06c684", value_213, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_47:
                            value_46 = value_47
                        if not isinstance(value_46, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_46):
                                    _stmt_stack.append([])
                                    try:
                                        value_214 = local_t2p_l235_26c22d455c_39.get()
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = _Cell(value_214)
                                        _stmt_stack[-1].append(value_215)
                                        value_216 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_215)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_47:
                                value_46 = value_47
                        if value_46 is not None:
                            raise value_46
            _stmt_stack.append([])
            try:
                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_217)
                raise _Return(value_217)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663 = False
def fn____npm_cache_packages_e149b34141797f1bdf_baee30a663(state, local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_baee30a663"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_baee30a663 = True
    with state._heap.frame(state, (local_t2p_l715_cfe8407563_0, local_t2p_l716_627dc18c6e_1, local_t2p_l717_52e2ccf3b4_2, local_t2p_l718_7619bdef54_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l718_7619bdef54_3.get()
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
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    value_20 = local_t2p_l718_7619bdef54_3.get()
                    _stmt_stack[-1].append(value_20)
                    value_19 = value_20
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_21 = local_t2p_l718_7619bdef54_3.get()
                            local_t2p_l719_923b901014_21 = value_21
                            _roots.scopes[-1].append(local_t2p_l719_923b901014_21)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_23 = local_t2p_l719_923b901014_21
                        value_24 = value_23.tag
                        value_25 = value_24 == 0
                        value_26 = value_25
                        if not value_25:
                            value_27 = local_t2p_l719_923b901014_21
                            value_28 = value_27.tag
                            value_29 = value_28 == 1
                            value_26 = value_29
                        if value_26:
                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_31)
                            value_30 = value_31
                        else:
                            value_32 = local_t2p_l719_923b901014_21
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("message")
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                            _stmt_stack[-1].append(value_35)
                            value_30 = value_35
                        value_36 = _roots.keep(value_30)
                    value_19 = value_36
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77 = False
def fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77(state, local_t2p_l1148_47a2de92d5_0, local_t2p_l1149_9821e3a5c3_1, local_t2p_l1150_5c304d2740_2, local_t2p_l1151_df4acaaa09_3, local_t2p_l1152_98e9b8f484_4, local_t2p_l1153_6cd3bb7472_5, local_t2p_l1154_e0e91b4285_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77, unit_232313f05355, unit_3d0c4d3b503e, unit_4412a4f85fff, unit_4d89f1d7a209, unit_71a4a3d5067f, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a6ebd21cccb4, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da3f6e1e77 = True
    with state._heap.frame(state, (local_t2p_l1148_47a2de92d5_0, local_t2p_l1149_9821e3a5c3_1, local_t2p_l1150_5c304d2740_2, local_t2p_l1151_df4acaaa09_3, local_t2p_l1152_98e9b8f484_4, local_t2p_l1153_6cd3bb7472_5, local_t2p_l1154_e0e91b4285_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("proto")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l1155_4e1c5f6b6a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1155_4e1c5f6b6a_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l1155_4e1c5f6b6a_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:29839")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("claim")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(2.0)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("function claim(inst, sentinel) {\n    const proto = Object.getPrototypeOf(inst);\n    // Runs on every construction, so `in` rather than the costlier `hasOwnProperty.call`. Sentinels are keys the group itself defines.\n    return sentinel in proto ? undefined : proto;\n}")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(True)
                _stmt_stack[-1].append(value_19)
                def value_20():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_20()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_9a59f7d1df), (state, ))
                value_21 = _roots.keep(value_20())
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_14, value_15, value_16, value_17, value_18, value_19, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    try:
                        value_27 = local_t2p_l1151_df4acaaa09_3.get()
                        value_28 = _Cell(value_27)
                        value_29 = local_t2p_l1152_98e9b8f484_4.get()
                        value_30 = _Cell(value_29)
                        value_31 = _Vector([value_28, value_30], 2)
                        local_t2p_l1156_b2736ff5fa_31 = _roots.bind(_Cell(value_31))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = _roots.keep(local_t2p_l1156_b2736ff5fa_31)
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("claim")
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(True)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_24, value_26, value_35, value_36, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = local_t2p_l1155_4e1c5f6b6a_10
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                value_46 = not (value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    try:
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_51)
                        return value_51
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
                        value_52 = _Cell("Object")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(True)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l1157_6c11c070c5_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l1157_6c11c070c5_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l1157_6c11c070c5_54
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = "defineProperty"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l1158_8d21511e14_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l1158_8d21511e14_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_63 = local_t2p_l1157_6c11c070c5_54
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l1158_8d21511e14_61
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l1159_12f04476ea_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l1159_12f04476ea_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = local_t2p_l1159_12f04476ea_67
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l1157_6c11c070c5_54
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l1158_8d21511e14_61
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_75 = local_t2p_l1155_4e1c5f6b6a_10
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l1152_98e9b8f484_4.get()
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_81)
                                    local_t2p_l1160_6c8c034605_81 = value_81
                                    _roots.scopes[-1].append(local_t2p_l1160_6c8c034605_81)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_83 = local_t2p_l1160_6c8c034605_81
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell("configurable")
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = True
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_84, value_85, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l1160_6c8c034605_81
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("get")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("get")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell("get() {\n            // Shadowed before computing, so a re-entrant read from a self-referential shape resolves to undefined instead of running the getter again. A data property rather than an accessor: an own accessor is the dictionary-mode transition this exists to avoid.\n            const desc = { configurable: true, writable: true, enumerable, value: undefined };\n            Object.defineProperty(this, key, desc);\n            // a compute that throws leaves the shadow behind, so later reads answer undefined instead of re-throwing; `defineLazy` did the same, and `defineLazyInternal`'s delete-on-catch would cost bytes in every bundle for a case only a throwing user getter reaches\n            desc.value = make(this);\n            Object.defineProperty(this, key, desc);\n            return desc.value;\n        }")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(False)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell(True)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = local_t2p_l1152_98e9b8f484_4.get()
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l1153_6cd3bb7472_5.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l1154_e0e91b4285_6.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    def value_104(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_105 = capture0.get()
                                            value_106 = _storage._copy_e18b50ad06c684(value_105, True)
                                            value_107 = _Cell(value_106)
                                            value_108 = capture1.get()
                                            value_109 = _storage._copy_e18b50ad06c684(value_108, True)
                                            value_110 = _Cell(value_109)
                                            value_111 = capture2.get()
                                            value_112 = _storage._copy_e18b50ad06c684(value_111, True)
                                            value_113 = _Cell(value_112)
                                            return value_104(value_107, value_110, value_113)
                                        return _Function(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59, invoke, clone, state._function_code(unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_80c0eb2e59), (state, capture0, capture1, capture2,))
                                    value_114 = _roots.keep(value_104(value_99, value_101, value_103))
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_93, value_94, value_95, value_96, value_97, value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_117)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l1160_6c8c034605_81
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("set")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell("set")
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("set(value) {\n            Object.defineProperty(this, key, { configurable: true, writable: true, enumerable, value });\n        }")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = _Cell(False)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(True)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l1152_98e9b8f484_4.get()
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = local_t2p_l1154_e0e91b4285_6.get()
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    def value_131(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_132 = capture0.get()
                                            value_133 = _storage._copy_e18b50ad06c684(value_132, True)
                                            value_134 = _Cell(value_133)
                                            value_135 = capture1.get()
                                            value_136 = _storage._copy_e18b50ad06c684(value_135, True)
                                            value_137 = _Cell(value_136)
                                            return value_131(value_134, value_137)
                                        return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_6d66bae8b4), (state, capture0, capture1,))
                                    value_138 = _roots.keep(value_131(value_128, value_130))
                                    value_139 = _Cell(value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_122, value_123, value_124, value_125, value_126, value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_120, value_121, value_141)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_143 = local_t2p_l1160_6c8c034605_81
                                value_144 = value_143
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _roots.keep(_Vector([value_78, value_80, value_145], 3))
                            local_t2p_l1161_eed74e8b28_146 = _roots.bind(_Cell(value_146))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_148 = _roots.keep(local_t2p_l1161_eed74e8b28_146)
                        value_149 = value_148
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_150)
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
            try:
                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_153)
                return value_153
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb = False
def fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb(state, local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1, local_t2p_l1164_4b9bf41520_2, local_t2p_l1165_8bd52573a1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a28d0c353178, unit_a4969f2b5aad, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dc88a08efb = True
    with state._heap.frame(state, (local_t2p_l1162_e6a8369cc0_0, local_t2p_l1163_0385e4fdb4_1, local_t2p_l1164_4b9bf41520_2, local_t2p_l1165_8bd52573a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("fn")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1166_b1b476dc6f_7 = value_7
                _roots.scopes[-1].append(local_t2p_l1166_b1b476dc6f_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l1166_b1b476dc6f_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("fn")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(0.0)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("() => value")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1165_8bd52573a1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        return value_18(value_21)
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4), (state, capture0,))
                value_22 = _roots.keep(value_18(value_17))
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_11, value_12, value_13, value_14, value_15, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_27 = local_t2p_l1166_b1b476dc6f_7
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l1167_fd2efa5cf4_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l1167_fd2efa5cf4_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = state.global____npm_cache_packages_e149b34141797f1bdf_def400f395.get()
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("CONSTANT_CATCH")
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_32, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l1168_3f78e27409_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l1168_3f78e27409_34)
                    except (_Return, _Thrown) as _stmt_error:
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
                        try:
                            value_36 = True
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                            local_t2p_l1169_09211bbcc4_37 = value_37
                            _roots.scopes[-1].append(local_t2p_l1169_09211bbcc4_37)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_39 = local_t2p_l1167_fd2efa5cf4_29
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l1168_3f78e27409_34
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l1169_09211bbcc4_37
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(True)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_40, value_42, value_44, value_45)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = local_t2p_l1169_09211bbcc4_37
                        value_48 = value_47
                    value_49 = _roots.keep(value_48)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_50 = local_t2p_l1166_b1b476dc6f_7
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_51)
                _stmt_stack[-1].append(value_52)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_53)
                return value_53
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3(state, local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1, local_t2p_l1234_31d2410eb2_2, local_t2p_l1235_32a929953e_3, local_t2p_l1236_b2972e2f1a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3, unit_a6ebd21cccb4, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_323d0d00c3 = True
    with state._heap.frame(state, (local_t2p_l1232_a20fc405fc_0, local_t2p_l1233_02930c609c_1, local_t2p_l1234_31d2410eb2_2, local_t2p_l1235_32a929953e_3, local_t2p_l1236_b2972e2f1a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1232_a20fc405fc_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1236_b2972e2f1a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1233_02930c609c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1234_31d2410eb2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1236_b2972e2f1a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_c107755e69(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142(state, local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1, local_t2p_l1267_d33e6ac9cb_2, local_t2p_l1268_099379b84d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142, unit_72f18560c671, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b6775e142 = True
    with state._heap.frame(state, (local_t2p_l1265_ed8f8ec145_0, local_t2p_l1266_4b898b4f34_1, local_t2p_l1267_d33e6ac9cb_2, local_t2p_l1268_099379b84d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1268_099379b84d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1265_ed8f8ec145_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1266_4b898b4f34_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1268_099379b84d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_b723e2e628(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1(state, local_t2p_l1457_fed9838c88_0, local_t2p_l1458_85e10000f8_1, local_t2p_l1459_5bea5bb229_2, local_t2p_l1460_7bb92ece33_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1, unit_961bc577af81
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1 = True
    with state._heap.frame(state, (local_t2p_l1457_fed9838c88_0, local_t2p_l1458_85e10000f8_1, local_t2p_l1459_5bea5bb229_2, local_t2p_l1460_7bb92ece33_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1460_7bb92ece33_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1457_fed9838c88_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1458_85e10000f8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_0107277efa(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b = False
def fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b(state, local_t2p_l1674_9f13339adc_0, local_t2p_l1675_fb8b5f4f14_1, local_t2p_l1676_cd24b91367_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b, unit_3d0c4d3b503e, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea0a9a86b = True
    with state._heap.frame(state, (local_t2p_l1674_9f13339adc_0, local_t2p_l1675_fb8b5f4f14_1, local_t2p_l1676_cd24b91367_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_4)
                        local_t2p_l1677_ab66f141b7_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l1677_ab66f141b7_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1677_ab66f141b7_4
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("safeint")
                        _stmt_stack[-1].append(value_8)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_9 = _Cell("Number")
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(True)
                                _stmt_stack[-1].append(value_10)
                                value_11 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_9, value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = _Cell("MIN_SAFE_INTEGER")
                                _stmt_stack[-1].append(value_13)
                                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell("Number")
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell(True)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_16, value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell("MAX_SAFE_INTEGER")
                                _stmt_stack[-1].append(value_20)
                                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _roots.keep(_Vector([value_15, value_22], 2))
                                local_t2p_l1678_c6eacc41ab_23 = _roots.bind(_Cell(value_23))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_25 = _roots.keep(local_t2p_l1678_c6eacc41ab_23)
                            value_26 = value_25
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_7, value_8, value_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l1677_ab66f141b7_4
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell("int32")
                        _stmt_stack[-1].append(value_33)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_34 = 2147483648.0
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_34,))
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = 2147483647.0
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _roots.keep(_Vector([value_38, value_41], 2))
                                local_t2p_l1679_46fe852cfd_42 = _roots.bind(_Cell(value_42))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = _roots.keep(local_t2p_l1679_46fe852cfd_42)
                            value_45 = value_44
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_32, value_33, value_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l1677_ab66f141b7_4
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell("uint32")
                        _stmt_stack[-1].append(value_52)
                        with _roots.heap.scope_context:
                            try:
                                value_53 = 0.0
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_53,))
                                value_55 = _Cell(value_54)
                                value_56 = 4294967295.0
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_56,))
                                value_58 = _Cell(value_57)
                                value_59 = _Vector([value_55, value_58], 2)
                                local_t2p_l1680_abe991f14e_59 = _roots.bind(_Cell(value_59))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l1680_abe991f14e_59)
                            value_62 = value_61
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_51, value_52, value_65)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l1677_ab66f141b7_4
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("float32")
                        _stmt_stack[-1].append(value_69)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_70 = 3.4028234663852886e38
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = 3.4028234663852886e38
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _roots.keep(_Vector([value_74, value_77], 2))
                                local_t2p_l1681_d4ba3146b3_78 = _roots.bind(_Cell(value_78))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_80 = _roots.keep(local_t2p_l1681_d4ba3146b3_78)
                            value_81 = value_80
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_68, value_69, value_84)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l1677_ab66f141b7_4
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell("float64")
                        _stmt_stack[-1].append(value_88)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_89 = _Cell("Number")
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(True)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_89, value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell("MAX_VALUE")
                                _stmt_stack[-1].append(value_93)
                                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell("Number")
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(True)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_98, value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = _Cell(value_100)
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell("MAX_VALUE")
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = _roots.keep(_Vector([value_97, value_104], 2))
                                local_t2p_l1682_9317f877b3_105 = _roots.bind(_Cell(value_105))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_107 = _roots.keep(local_t2p_l1682_9317f877b3_105)
                            value_108 = value_107
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell(value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_87, value_88, value_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_113 = local_t2p_l1677_ab66f141b7_4
                    value_114 = value_113
                _roots.operands[0].append(value_114)
                return value_114
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98(state, local_t2p_l1796_098da13589_0, local_t2p_l1797_583abe6cce_1, local_t2p_l1798_f92d3c0738_2, local_t2p_l1799_9a9d270da1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98, unit_3d0c4d3b503e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b94e93ff98 = True
    with state._heap.frame(state, (local_t2p_l1796_098da13589_0, local_t2p_l1797_583abe6cce_1, local_t2p_l1798_f92d3c0738_2, local_t2p_l1799_9a9d270da1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1799_9a9d270da1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1800_9f6d11f8b0_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l1801_9eb8df6596_8 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_10 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_12 = local_t2p_l1800_9f6d11f8b0_7.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_13, value_14)
                                    _stmt_stack[-1].append(value_15)
                                    local_t2p_l1801_9eb8df6596_8.value = value_15
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_11:
                                if value_11.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1802_17c11b5b6a_15 = _roots.bind(_Cell(value_11.value))
                                        with _roots.heap.statement_context:
                                            value_17 = None
                                            try:
                                                try:
                                                    def value_19():
                                                        with _roots.heap.statement_context:
                                                            value_20 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_22 = local_t2p_l1800_9f6d11f8b0_7.get()
                                                                        _stmt_stack[-1].append(value_22)
                                                                        value_23 = _Cell(value_22)
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_23)
                                                                except _Thrown as value_21:
                                                                    if value_21.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l1803_f4c2f3757b_24 = _roots.bind(_Cell(value_21.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_21:
                                                                value_20 = value_21
                                                            if not isinstance(value_20, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_20):
                                                                        pass
                                                                except BaseException as value_21:
                                                                    value_20 = value_21
                                                            if value_20 is not None:
                                                                raise value_20
                                                    value_19()
                                                except _Thrown as value_18:
                                                    if value_18.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1804_e97a3c71a2_25 = _roots.bind(_Cell(value_18.value))
                                                    else:
                                                        raise
                                            except BaseException as value_18:
                                                value_17 = value_18
                                            if not isinstance(value_17, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_17):
                                                        pass
                                                except BaseException as value_18:
                                                    value_17 = value_18
                                            if value_17 is not None:
                                                raise value_17
                                        _stmt_stack.append([])
                                        try:
                                            value_27 = local_t2p_l1802_17c11b5b6a_15.get()
                                            _stmt_stack[-1].append(value_27)
                                            raise _Thrown("_exception_e18b50ad06c684", value_27, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_11:
                            value_10 = value_11
                        if not isinstance(value_10, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_10):
                                    pass
                            except BaseException as value_11:
                                value_10 = value_11
                        if value_10 is not None:
                            raise value_10
                    value_28 = local_t2p_l1801_9eb8df6596_8.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                local_t2p_l1805_e6b1443515_29 = value_29
                _roots.scopes[-1].append(local_t2p_l1805_e6b1443515_29)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l1806_b3808705ac_30 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_32 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l1800_9f6d11f8b0_7.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l1806_b3808705ac_30.value = value_37
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_33:
                                if value_33.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1807_3763327257_37 = _roots.bind(_Cell(value_33.value))
                                        with _roots.heap.statement_context:
                                            value_39 = None
                                            try:
                                                try:
                                                    def value_41():
                                                        with _roots.heap.statement_context:
                                                            value_42 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_44 = local_t2p_l1800_9f6d11f8b0_7.get()
                                                                        _stmt_stack[-1].append(value_44)
                                                                        value_45 = _Cell(value_44)
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_45)
                                                                except _Thrown as value_43:
                                                                    if value_43.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l1808_8d3b704df6_46 = _roots.bind(_Cell(value_43.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_43:
                                                                value_42 = value_43
                                                            if not isinstance(value_42, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_42):
                                                                        pass
                                                                except BaseException as value_43:
                                                                    value_42 = value_43
                                                            if value_42 is not None:
                                                                raise value_42
                                                    value_41()
                                                except _Thrown as value_40:
                                                    if value_40.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1809_c7c1522d57_47 = _roots.bind(_Cell(value_40.value))
                                                    else:
                                                        raise
                                            except BaseException as value_40:
                                                value_39 = value_40
                                            if not isinstance(value_39, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_39):
                                                        pass
                                                except BaseException as value_40:
                                                    value_39 = value_40
                                            if value_39 is not None:
                                                raise value_39
                                        _stmt_stack.append([])
                                        try:
                                            value_49 = local_t2p_l1807_3763327257_37.get()
                                            _stmt_stack[-1].append(value_49)
                                            raise _Thrown("_exception_e18b50ad06c684", value_49, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_33:
                            value_32 = value_33
                        if not isinstance(value_32, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_32):
                                    pass
                            except BaseException as value_33:
                                value_32 = value_33
                        if value_32 is not None:
                            raise value_32
                    value_50 = local_t2p_l1806_b3808705ac_30.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                local_t2p_l1810_149d83d473_51 = value_51
                _roots.scopes[-1].append(local_t2p_l1810_149d83d473_51)
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l1800_9f6d11f8b0_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(2.0)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_54, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_57 = _Cell("Number")
                        _stmt_stack[-1].append(value_57)
                        value_58 = _Cell(True)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_57, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1811_fc8bc43709_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1811_fc8bc43709_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_61 = local_t2p_l1811_fc8bc43709_59
                        value_62 = _Cell(value_61)
                        _stmt_stack[-1].append(value_62)
                        value_63 = "isNaN"
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l1812_08ddfd15f3_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l1812_08ddfd15f3_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l1811_fc8bc43709_59
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l1812_08ddfd15f3_66
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                        _stmt_stack[-1].append(value_72)
                        local_t2p_l1813_869e7240c7_72 = value_72
                        _roots.scopes[-1].append(local_t2p_l1813_869e7240c7_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_74 = local_t2p_l1813_869e7240c7_72
                    value_75 = _Cell(value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = local_t2p_l1811_fc8bc43709_59
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = local_t2p_l1812_08ddfd15f3_66
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_80 = _Cell("Number")
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(True)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    local_t2p_l1814_a6b4e07565_82 = value_82
                                    _roots.scopes[-1].append(local_t2p_l1814_a6b4e07565_82)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l1814_a6b4e07565_82
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = "parseInt"
                                    value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l1815_54b1aa7ace_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l1815_54b1aa7ace_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l1814_a6b4e07565_82
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l1815_54b1aa7ace_89
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    local_t2p_l1816_4de8ee08d1_95 = value_95
                                    _roots.scopes[-1].append(local_t2p_l1816_4de8ee08d1_95)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_97 = local_t2p_l1816_4de8ee08d1_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = local_t2p_l1814_a6b4e07565_82
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l1815_54b1aa7ace_89
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                with _roots.heap.scope_context:
                                    try:
                                        value_103 = local_t2p_l1805_e6b1443515_29
                                        value_104 = _Cell(value_103)
                                        value_105 = 10.0
                                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_105,))
                                        value_107 = _Cell(value_106)
                                        value_108 = _Vector([value_104, value_107], 2)
                                        local_t2p_l1817_f1d8fe27b6_108 = _roots.bind(_Cell(value_108))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_110 = _roots.keep(local_t2p_l1817_f1d8fe27b6_108)
                                    value_111 = value_110
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_112)
                                _stmt_stack[-1].append(value_113)
                                value_114 = value_113
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _roots.keep(_Vector([value_115], 1))
                            local_t2p_l1818_e739cb0fcb_116 = _roots.bind(_Cell(value_116))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_118 = _roots.keep(local_t2p_l1818_e739cb0fcb_116)
                        value_119 = value_118
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = value_121
                raise _Return(value_122)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_123)
                raise _Return(value_123)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb = False
def fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb(state, local_t2p_l1827_f7662526a7_0, local_t2p_l1828_cf725f22ef_1, local_t2p_l1829_2c9532b21a_2, local_t2p_l1830_6c6df83558_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb, unit_a6ebd21cccb4, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1dc2913ecb = True
    with state._heap.frame(state, (local_t2p_l1827_f7662526a7_0, local_t2p_l1828_cf725f22ef_1, local_t2p_l1829_2c9532b21a_2, local_t2p_l1830_6c6df83558_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1830_6c6df83558_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1827_f7662526a7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1828_cf725f22ef_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1830_6c6df83558_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_83a026f2af(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712(state, local_t2p_l1926_14e96e0839_0, local_t2p_l1927_99582d3672_1, local_t2p_l1928_f233828936_2, local_t2p_l1929_4085aa7148_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712, unit_27fa1200fdb8, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b45bca6712 = True
    with state._heap.frame(state, (local_t2p_l1926_14e96e0839_0, local_t2p_l1927_99582d3672_1, local_t2p_l1928_f233828936_2, local_t2p_l1929_4085aa7148_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_5 = True
                            value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_5,))
                            local_t2p_l1930_d101fcf8e2_6 = value_6
                            _roots.scopes[-1].append(local_t2p_l1930_d101fcf8e2_6)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_8 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = local_t2p_l1930_d101fcf8e2_6
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = _Cell(False)
                            _stmt_stack[-1].append(value_12)
                            value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleAssign_8091____8a03ad5090(state, value_9, value_11, value_12)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_14 = local_t2p_l1930_d101fcf8e2_6
                        value_15 = value_14
                    value_16 = _roots.keep(value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("undefined")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_17, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc = False
def fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc, unit_8bbb157562b1, unit_a87369164ae0
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74fb8a8ccc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:401")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("getEnumValues")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function getEnumValues(entries) {\n    const numericValues = Object.values(entries).filter((v) => typeof v === \"number\");\n    const values = Object.entries(entries)\n        .filter(([k, _]) => numericValues.indexOf(+k) === -1)\n        .map(([_, v]) => v);\n    return values;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_d1d5b7bb9a), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19, unit_8bbb157562b1, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab3f78fe19 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:1449")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("cached")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function cached(getter) {\n    return new Cached(getter);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01, unit_8bbb157562b1, unit_a4969f2b5aad
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_f as unit_a4969f2b5aad
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_87bbff4b01 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:8008")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("isObject")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function isObject(data) {\n    return typeof data === \"object\" && data !== null && !Array.isArray(data);\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d, invoke, clone, state._function_code(unit_a4969f2b5aad.fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1c61e6fef3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8dd50283d5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821(state, local_t2p_l2164_d42d538b08_0, local_t2p_l2165_2db45e4e8b_1, local_t2p_l2166_d0676de4a1_2, local_t2p_l2167_87c3888e67_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821, unit_c5fed1039dd5, unit_d0e6c0871e2b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_d as unit_d0e6c0871e2b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fa975d5821 = True
    with state._heap.frame(state, (local_t2p_l2164_d42d538b08_0, local_t2p_l2165_2db45e4e8b_1, local_t2p_l2166_d0676de4a1_2, local_t2p_l2167_87c3888e67_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2165_2db45e4e8b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2167_87c3888e67_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2164_d42d538b08_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2167_87c3888e67_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2167_87c3888e67_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2167_87c3888e67_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2167_87c3888e67_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d0e6c0871e2b.fn____npm_cache_packages_e149b34141797f1bdf_385700f4e6(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e60219a637(state, local_t2p_l2172_eb77ed1e84_0, local_t2p_l2173_c718be7f16_1, local_t2p_l2174_e12d54565e_2, local_t2p_l2175_b072bcca05_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e60219a637"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637, unit_178ba6e42234, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e60219a637 = True
    with state._heap.frame(state, (local_t2p_l2172_eb77ed1e84_0, local_t2p_l2173_c718be7f16_1, local_t2p_l2174_e12d54565e_2, local_t2p_l2175_b072bcca05_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2173_c718be7f16_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2175_b072bcca05_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2172_eb77ed1e84_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2175_b072bcca05_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2175_b072bcca05_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_46c312678b(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf, unit_178ba6e42234, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b9bec9baf = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:24212")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("parsedType")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function parsedType(data) {\n    const t = typeof data;\n    switch (t) {\n        case \"number\": {\n            return Number.isNaN(data) ? \"nan\" : \"number\";\n        }\n        case \"object\": {\n            if (data === null) {\n                return \"null\";\n            }\n            if (Array.isArray(data)) {\n                return \"array\";\n            }\n            const obj = data;\n            if (obj && Object.getPrototypeOf(obj) !== Object.prototype && \"constructor\" in obj && obj.constructor) {\n                return obj.constructor.name;\n            }\n        }\n    }\n    return t;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e771134143(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e771134143, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_e771134143), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad, unit_8bbb157562b1, unit_8fb20d2375d2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f78d04ad = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:26060")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("uint8ArrayToBase64url")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function uint8ArrayToBase64url(bytes) {\n    return uint8ArrayToBase64(bytes).replace(/\\+/g, \"-\").replace(/\\//g, \"_\").replace(/=/g, \"\");\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_b1b2afc3fa), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461, unit_8bbb157562b1, unit_eff2fff6b687
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5ca0b461 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:27461")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("members")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function members(proto, table) {\n    for (const key in table) {\n        const desc = Object.getOwnPropertyDescriptor(table, key);\n        // a getter installs as written, so it stays live: `description` reads through to the registry on every access. not enumerable: an object literal's is, and a prototype member never was\n        if (desc.get)\n            Object.defineProperty(proto, key, { ...desc, enumerable: false });\n        // a method materializes bound on first read, which is what keeps a detached member working: `const opt = schema.optional; opt()`\n        else\n            defineBound(proto, key, desc.value);\n    }\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_fd4ead0ce4), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7353af2e6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("propertyKeyTypes")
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
