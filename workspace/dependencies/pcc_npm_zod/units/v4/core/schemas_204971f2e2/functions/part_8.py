# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_561206c11d = False
def fn____npm_cache_packages_e149b34141797f1bdf_561206c11d(state, local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_561206c11d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_561206c11d, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_561206c11d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_561206c11d = True
    with state._heap.frame(state, (local_t2p_l325_70cef00322_0, local_t2p_l326_c078a6d1d4_1, local_t2p_l327_e6eb69a503_2, local_t2p_l328_670452ffce_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("keys")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l329_66e44cccec_7 = value_7
                _roots.scopes[-1].append(local_t2p_l329_66e44cccec_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("ownSymbols")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l330_a7a556d2e6_11 = value_11
                _roots.scopes[-1].append(local_t2p_l330_a7a556d2e6_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("symbolKeys")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l331_04a0b96ad3_15 = value_15
                _roots.scopes[-1].append(local_t2p_l331_04a0b96ad3_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("allKeys")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l332_2e8e5cea2c_19 = value_19
                _roots.scopes[-1].append(local_t2p_l332_2e8e5cea2c_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("okeys")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l333_c4a0bbdee7_23 = value_23
                _roots.scopes[-1].append(local_t2p_l333_c4a0bbdee7_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l329_66e44cccec_7
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_27 = _Cell("Object")
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(True)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_27, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l334_b526001ead_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l334_b526001ead_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l334_b526001ead_29
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = "keys"
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l335_a902c26e78_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l335_a902c26e78_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_38 = local_t2p_l334_b526001ead_29
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = local_t2p_l335_a902c26e78_36
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                        _stmt_stack[-1].append(value_42)
                        local_t2p_l336_38fbb941ca_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l336_38fbb941ca_42)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_44 = local_t2p_l336_38fbb941ca_42
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l334_b526001ead_29
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = local_t2p_l335_a902c26e78_36
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l328_670452ffce_3.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell("shape")
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_51, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _roots.keep(_Vector([value_54], 1))
                            local_t2p_l337_e2a8cb9c5b_55 = _roots.bind(_Cell(value_55))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_57 = _roots.keep(local_t2p_l337_e2a8cb9c5b_55)
                        value_58 = value_57
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = value_60
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_64 = local_t2p_l330_a7a556d2e6_11
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_66 = _Cell("Object")
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell(True)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        local_t2p_l338_73e917c1d2_68 = value_68
                        _roots.scopes[-1].append(local_t2p_l338_73e917c1d2_68)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_70 = local_t2p_l338_73e917c1d2_68
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        value_72 = "getOwnPropertySymbols"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_71, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l339_697156627f_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l339_697156627f_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l338_73e917c1d2_68
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l339_697156627f_75
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_78, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l340_8671252379_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l340_8671252379_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_83 = local_t2p_l340_8671252379_81
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l338_73e917c1d2_68
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l339_697156627f_75
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_89 = local_t2p_l328_670452ffce_3.get()
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell("shape")
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_90, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _roots.keep(_Vector([value_93], 1))
                            local_t2p_l341_e05c5baa67_94 = _roots.bind(_Cell(value_94))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_96 = _roots.keep(local_t2p_l341_e05c5baa67_94)
                        value_97 = value_96
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_84, value_86, value_88, value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = value_99
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_65, value_101)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_103 = local_t2p_l331_04a0b96ad3_15
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = local_t2p_l330_a7a556d2e6_11
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell("length")
                _stmt_stack[-1].append(value_109)
                value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_111)
                if value_112:
                    value_114 = local_t2p_l330_a7a556d2e6_11
                    value_115 = _Cell(value_114)
                    _stmt_stack[-1].append(value_115)
                    value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                    _stmt_stack[-1].append(value_116)
                    value_113 = value_116
                else:
                    value_117 = state.global____npm_cache_packages_e149b34141797f1bdf_b93835efc6.get()
                    _stmt_stack[-1].append(value_117)
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = _Cell("NO_SYMBOL_KEYS")
                    _stmt_stack[-1].append(value_119)
                    value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_118, value_119)
                    _stmt_stack[-1].append(value_120)
                    value_113 = value_120
                value_121 = _Cell(value_113)
                _stmt_stack[-1].append(value_121)
                value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_121)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_123 = local_t2p_l332_2e8e5cea2c_19
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = local_t2p_l331_04a0b96ad3_15
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("length")
                _stmt_stack[-1].append(value_129)
                value_130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_128, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_131)
                if value_132:
                    with _roots.heap.scope_context:
                        try:
                            value_134 = _Vector([], 0)
                            local_t2p_l342_b343c6b969_134 = _roots.bind(_Cell(value_134))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_136 = _roots.keep(local_t2p_l342_b343c6b969_134)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l329_66e44cccec_7
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_137, value_141)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_143 = _roots.keep(local_t2p_l342_b343c6b969_134)
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l331_04a0b96ad3_15
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_144, value_148)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_150 = _roots.keep(local_t2p_l342_b343c6b969_134)
                        value_151 = value_150
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_152)
                    _stmt_stack[-1].append(value_153)
                    value_133 = value_153
                else:
                    value_154 = local_t2p_l329_66e44cccec_7
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                    _stmt_stack[-1].append(value_156)
                    value_133 = value_156
                value_157 = _Cell(value_133)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_124, value_157)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_159 = local_t2p_l332_2e8e5cea2c_19
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l343_a5205c3b57_163 = _roots.bind(_Cell(value_163))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_165 = local_t2p_l343_a5205c3b57_163.get()
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(0.0)
                        _stmt_stack[-1].append(value_167)
                        value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_166, value_167)
                        local_t2p_l344_14dfc5db96_168 = value_168
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_170 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_172 = local_t2p_l344_14dfc5db96_168
                                            value_173 = value_172 >= 0.0
                                            value_174 = value_173
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_174:
                                            break
                                        try:
                                            def value_175():
                                                nonlocal local_t2p_l344_14dfc5db96_168
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_176 = local_t2p_l343_a5205c3b57_163.get()
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = local_t2p_l344_14dfc5db96_168
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_177, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        local_t2p_l345_3f7dd99a61_180 = value_180
                                                        _roots.scopes[-1].append(local_t2p_l345_3f7dd99a61_180)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_182 = local_t2p_l328_670452ffce_3.get()
                                                                _stmt_stack[-1].append(value_182)
                                                                value_183 = _Cell(value_182)
                                                                _stmt_stack[-1].append(value_183)
                                                                value_184 = _Cell("shape")
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_183, value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                local_t2p_l346_6915abd1f2_185 = value_185
                                                                _roots.scopes[-1].append(local_t2p_l346_6915abd1f2_185)
                                                            value_187 = local_t2p_l346_6915abd1f2_185
                                                            value_188 = value_187.tag
                                                            value_189 = value_188 == 0
                                                            value_190 = value_189
                                                            if not value_189:
                                                                value_191 = local_t2p_l346_6915abd1f2_185
                                                                value_192 = value_191.tag
                                                                value_193 = value_192 == 1
                                                                value_190 = value_193
                                                            if value_190:
                                                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_195)
                                                                value_194 = value_195
                                                            else:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_196 = local_t2p_l346_6915abd1f2_185
                                                                        value_197 = _Cell(value_196)
                                                                        _stmt_stack[-1].append(value_197)
                                                                        value_198 = local_t2p_l345_3f7dd99a61_180
                                                                        value_199 = _Cell(value_198)
                                                                        _stmt_stack[-1].append(value_199)
                                                                        value_200 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_197, value_199)
                                                                        _stmt_stack[-1].append(value_200)
                                                                        local_t2p_l347_8684e3be51_200 = value_200
                                                                        _roots.scopes[-1].append(local_t2p_l347_8684e3be51_200)
                                                                    value_202 = local_t2p_l347_8684e3be51_200
                                                                    value_203 = value_202.tag
                                                                    value_204 = value_203 == 0
                                                                    value_205 = value_204
                                                                    if not value_204:
                                                                        value_206 = local_t2p_l347_8684e3be51_200
                                                                        value_207 = value_206.tag
                                                                        value_208 = value_207 == 1
                                                                        value_205 = value_208
                                                                    if value_205:
                                                                        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_210)
                                                                        value_209 = value_210
                                                                    else:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_211 = local_t2p_l347_8684e3be51_200
                                                                                value_212 = _Cell(value_211)
                                                                                _stmt_stack[-1].append(value_212)
                                                                                value_213 = _Cell("_zod")
                                                                                _stmt_stack[-1].append(value_213)
                                                                                value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_212, value_213)
                                                                                _stmt_stack[-1].append(value_214)
                                                                                local_t2p_l348_5ae7dcd2e8_214 = value_214
                                                                                _roots.scopes[-1].append(local_t2p_l348_5ae7dcd2e8_214)
                                                                            value_216 = local_t2p_l348_5ae7dcd2e8_214
                                                                            value_217 = value_216.tag
                                                                            value_218 = value_217 == 0
                                                                            value_219 = value_218
                                                                            if not value_218:
                                                                                value_220 = local_t2p_l348_5ae7dcd2e8_214
                                                                                value_221 = value_220.tag
                                                                                value_222 = value_221 == 1
                                                                                value_219 = value_222
                                                                            if value_219:
                                                                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                _stmt_stack[-1].append(value_224)
                                                                                value_223 = value_224
                                                                            else:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_225 = local_t2p_l348_5ae7dcd2e8_214
                                                                                        value_226 = _Cell(value_225)
                                                                                        _stmt_stack[-1].append(value_226)
                                                                                        value_227 = _Cell("traits")
                                                                                        _stmt_stack[-1].append(value_227)
                                                                                        value_228 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_226, value_227)
                                                                                        _stmt_stack[-1].append(value_228)
                                                                                        local_t2p_l349_5e2d6d5316_228 = _roots.bind(_Cell(value_228))
                                                                                    value_230 = local_t2p_l349_5e2d6d5316_228.get()
                                                                                    _stmt_stack[-1].append(value_230)
                                                                                    value_231 = value_230.tag
                                                                                    value_232 = value_231 == 0
                                                                                    value_233 = value_232
                                                                                    if not value_232:
                                                                                        value_234 = local_t2p_l349_5e2d6d5316_228.get()
                                                                                        _stmt_stack[-1].append(value_234)
                                                                                        value_235 = value_234.tag
                                                                                        value_236 = value_235 == 1
                                                                                        value_233 = value_236
                                                                                    if value_233:
                                                                                        value_238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                        _stmt_stack[-1].append(value_238)
                                                                                        value_237 = value_238
                                                                                    else:
                                                                                        def value_239():
                                                                                            nonlocal local_t2p_l344_14dfc5db96_168
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_240 = local_t2p_l349_5e2d6d5316_228.get()
                                                                                                    local_t2p_l350_8dda48208b_240 = value_240
                                                                                                    _roots.scopes[-1].append(local_t2p_l350_8dda48208b_240)
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_242 = local_t2p_l350_8dda48208b_240
                                                                                                    value_243 = _Cell(value_242)
                                                                                                    _stmt_stack[-1].append(value_243)
                                                                                                    value_244 = "has"
                                                                                                    value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_244,))
                                                                                                    _stmt_stack[-1].append(value_245)
                                                                                                    value_246 = _Cell(value_245)
                                                                                                    _stmt_stack[-1].append(value_246)
                                                                                                    value_247 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_243, value_246)
                                                                                                    _stmt_stack[-1].append(value_247)
                                                                                                    local_t2p_l351_b2d5fd1391_247 = value_247
                                                                                                    _roots.scopes[-1].append(local_t2p_l351_b2d5fd1391_247)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_249 = local_t2p_l350_8dda48208b_240
                                                                                                    value_250 = _Cell(value_249)
                                                                                                    _stmt_stack[-1].append(value_250)
                                                                                                    value_251 = local_t2p_l351_b2d5fd1391_247
                                                                                                    value_252 = _Cell(value_251)
                                                                                                    _stmt_stack[-1].append(value_252)
                                                                                                    value_253 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_250, value_252)
                                                                                                    _stmt_stack[-1].append(value_253)
                                                                                                    local_t2p_l352_a99d0414e6_253 = value_253
                                                                                                    _roots.scopes[-1].append(local_t2p_l352_a99d0414e6_253)
                                                                                                value_255 = local_t2p_l352_a99d0414e6_253
                                                                                                value_256 = _Cell(value_255)
                                                                                                _stmt_stack[-1].append(value_256)
                                                                                                value_257 = local_t2p_l350_8dda48208b_240
                                                                                                value_258 = _Cell(value_257)
                                                                                                _stmt_stack[-1].append(value_258)
                                                                                                value_259 = local_t2p_l351_b2d5fd1391_247
                                                                                                value_260 = _Cell(value_259)
                                                                                                _stmt_stack[-1].append(value_260)
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_261 = "$ZodType"
                                                                                                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                                                                                        value_263 = _Cell(value_262)
                                                                                                        value_264 = _Vector([value_263], 1)
                                                                                                        local_t2p_l353_e7ab0aad91_264 = _roots.bind(_Cell(value_264))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    value_266 = _roots.keep(local_t2p_l353_e7ab0aad91_264)
                                                                                                    value_267 = value_266
                                                                                                value_268 = _Cell(value_267)
                                                                                                _stmt_stack[-1].append(value_268)
                                                                                                value_269 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_256, value_258, value_260, value_268)
                                                                                                _stmt_stack[-1].append(value_269)
                                                                                                value_270 = value_269
                                                                                            return value_270
                                                                                        value_271 = _roots.keep(value_239())
                                                                                        value_237 = value_271
                                                                                    value_272 = _roots.keep(value_237)
                                                                                value_223 = value_272
                                                                            value_273 = _roots.keep(value_223)
                                                                        value_209 = value_273
                                                                    value_274 = _roots.keep(value_209)
                                                                value_194 = value_274
                                                            value_275 = _roots.keep(value_194)
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_276)
                                                        value_278 = not (value_277)
                                                        value_279 = value_278
                                                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_279,))
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = _Cell(value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_281)
                                                        if value_282:
                                                            with _roots.heap.statement_context:
                                                                value_283 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_283)
                                                                value_284 = _Cell(True)
                                                                _stmt_stack[-1].append(value_284)
                                                                value_285 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_283, value_284)
                                                                _stmt_stack[-1].append(value_285)
                                                                value_286 = _Cell(value_285)
                                                                _stmt_stack[-1].append(value_286)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_287 = "Invalid element at key \""
                                                                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                                                                        _stmt_stack[-1].append(value_288)
                                                                        value_289 = _Cell(value_288)
                                                                        _stmt_stack[-1].append(value_289)
                                                                        value_290 = _Cell("String")
                                                                        _stmt_stack[-1].append(value_290)
                                                                        value_291 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_291)
                                                                        value_292 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_290, value_291)
                                                                        _stmt_stack[-1].append(value_292)
                                                                        value_293 = _Cell(value_292)
                                                                        _stmt_stack[-1].append(value_293)
                                                                        value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                        _stmt_stack[-1].append(value_294)
                                                                        value_295 = _Cell(value_294)
                                                                        _stmt_stack[-1].append(value_295)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_296 = local_t2p_l345_3f7dd99a61_180
                                                                                value_297 = _Cell(value_296)
                                                                                value_298 = _Vector([value_297], 1)
                                                                                local_t2p_l354_3cc7795cc5_298 = _roots.bind(_Cell(value_298))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_300 = _roots.keep(local_t2p_l354_3cc7795cc5_298)
                                                                            value_301 = value_300
                                                                        value_302 = _Cell(value_301)
                                                                        _stmt_stack[-1].append(value_302)
                                                                        value_303 = _Cell("String")
                                                                        _stmt_stack[-1].append(value_303)
                                                                        value_304 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_304)
                                                                        value_305 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_293, value_295, value_302, value_303, value_304)
                                                                        _stmt_stack[-1].append(value_305)
                                                                        value_306 = _Cell(value_305)
                                                                        _stmt_stack[-1].append(value_306)
                                                                        value_307 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_306)
                                                                        _stmt_stack[-1].append(value_307)
                                                                        value_308 = _Cell(value_307)
                                                                        _stmt_stack[-1].append(value_308)
                                                                        value_309 = "\": expected a Zod schema"
                                                                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                                                                        _stmt_stack[-1].append(value_310)
                                                                        value_311 = _Cell(value_310)
                                                                        _stmt_stack[-1].append(value_311)
                                                                        value_312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_308, value_311)
                                                                        _stmt_stack[-1].append(value_312)
                                                                        value_313 = _Cell(value_312)
                                                                        _stmt_stack[-1].append(value_313)
                                                                        value_314 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_289, value_313)
                                                                        _stmt_stack[-1].append(value_314)
                                                                        value_315 = _Cell(value_314)
                                                                        _stmt_stack[-1].append(value_315)
                                                                        value_316 = _roots.keep(_Vector([value_315], 1))
                                                                        local_t2p_l355_f589554cb5_316 = _roots.bind(_Cell(value_316))
                                                                    value_318 = _roots.keep(local_t2p_l355_f589554cb5_316)
                                                                    value_319 = value_318
                                                                value_320 = _Cell(value_319)
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_286, value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_321, True)
                                                        else:
                                                            pass
                                            value_175()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_322():
                                                nonlocal local_t2p_l344_14dfc5db96_168
                                                _stmt_stack.append([])
                                                try:
                                                    value_323 = local_t2p_l343_a5205c3b57_163.get()
                                                    _stmt_stack[-1].append(value_323)
                                                    value_324 = _Cell(value_323)
                                                    _stmt_stack[-1].append(value_324)
                                                    value_325 = local_t2p_l344_14dfc5db96_168
                                                    value_326 = value_325 + 1.0
                                                    value_327 = _Cell(value_326)
                                                    _stmt_stack[-1].append(value_327)
                                                    value_328 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_324, value_327)
                                                    local_t2p_l344_14dfc5db96_168 = value_328
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_322()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_171:
                                if value_171.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l356_bd67c8ae33_328 = _roots.bind(_Cell(value_171.value))
                                        with _roots.heap.statement_context:
                                            value_330 = None
                                            try:
                                                try:
                                                    def value_332():
                                                        nonlocal local_t2p_l344_14dfc5db96_168
                                                        with _roots.heap.statement_context:
                                                            value_333 = local_t2p_l343_a5205c3b57_163.get()
                                                            _stmt_stack[-1].append(value_333)
                                                            value_334 = _Cell(value_333)
                                                            _stmt_stack[-1].append(value_334)
                                                            value_335 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_334)
                                                    value_332()
                                                except _Thrown as value_331:
                                                    if value_331.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l357_942e417ea2_335 = _roots.bind(_Cell(value_331.value))
                                                    else:
                                                        raise
                                            except BaseException as value_331:
                                                value_330 = value_331
                                            if not isinstance(value_330, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_330):
                                                        pass
                                                except BaseException as value_331:
                                                    value_330 = value_331
                                            if value_330 is not None:
                                                raise value_330
                                        _stmt_stack.append([])
                                        try:
                                            value_337 = local_t2p_l356_bd67c8ae33_328.get()
                                            _stmt_stack[-1].append(value_337)
                                            raise _Thrown("_exception_e18b50ad06c684", value_337, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_171:
                            value_170 = value_171
                        if not isinstance(value_170, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_170):
                                    _stmt_stack.append([])
                                    try:
                                        value_338 = local_t2p_l343_a5205c3b57_163.get()
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = _Cell(value_338)
                                        _stmt_stack[-1].append(value_339)
                                        value_340 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_339)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_171:
                                value_170 = value_171
                        if value_170 is not None:
                            raise value_170
            _stmt_stack.append([])
            try:
                value_341 = local_t2p_l333_c4a0bbdee7_23
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_343 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_344)
                        _stmt_stack[-1].append(value_345)
                        local_t2p_l358_0a0b7adb78_345 = value_345
                        _roots.scopes[-1].append(local_t2p_l358_0a0b7adb78_345)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_347 = local_t2p_l358_0a0b7adb78_345
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = "optionalKeys"
                        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
                        _stmt_stack[-1].append(value_350)
                        value_351 = _Cell(value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_348, value_351)
                        _stmt_stack[-1].append(value_352)
                        local_t2p_l359_4d42653e51_352 = value_352
                        _roots.scopes[-1].append(local_t2p_l359_4d42653e51_352)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_354 = local_t2p_l358_0a0b7adb78_345
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = local_t2p_l359_4d42653e51_352
                        value_357 = _Cell(value_356)
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_355, value_357)
                        _stmt_stack[-1].append(value_358)
                        local_t2p_l360_0fb3d2e78f_358 = value_358
                        _roots.scopes[-1].append(local_t2p_l360_0fb3d2e78f_358)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_360 = local_t2p_l360_0fb3d2e78f_358
                    value_361 = _Cell(value_360)
                    _stmt_stack[-1].append(value_361)
                    value_362 = local_t2p_l358_0a0b7adb78_345
                    value_363 = _Cell(value_362)
                    _stmt_stack[-1].append(value_363)
                    value_364 = local_t2p_l359_4d42653e51_352
                    value_365 = _Cell(value_364)
                    _stmt_stack[-1].append(value_365)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_366 = local_t2p_l328_670452ffce_3.get()
                            _stmt_stack[-1].append(value_366)
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = _Cell("shape")
                            _stmt_stack[-1].append(value_368)
                            value_369 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_367, value_368)
                            _stmt_stack[-1].append(value_369)
                            value_370 = _Cell(value_369)
                            _stmt_stack[-1].append(value_370)
                            value_371 = _roots.keep(_Vector([value_370], 1))
                            local_t2p_l361_5f6d7b4964_371 = _roots.bind(_Cell(value_371))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_373 = _roots.keep(local_t2p_l361_5f6d7b4964_371)
                        value_374 = value_373
                    value_375 = _Cell(value_374)
                    _stmt_stack[-1].append(value_375)
                    value_376 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_361, value_363, value_365, value_375)
                    _stmt_stack[-1].append(value_376)
                    value_377 = value_376
                value_378 = _Cell(value_377)
                _stmt_stack[-1].append(value_378)
                value_379 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_342, value_378)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_380 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_380)
                        local_t2p_l362_879b73cb89_380 = value_380
                        _roots.scopes[-1].append(local_t2p_l362_879b73cb89_380)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_382 = local_t2p_l362_879b73cb89_380
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = local_t2p_l328_670452ffce_3.get()
                        _stmt_stack[-1].append(value_384)
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_383, value_385)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_387 = local_t2p_l362_879b73cb89_380
                        value_388 = _Cell(value_387)
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell("allKeys")
                        _stmt_stack[-1].append(value_389)
                        value_390 = local_t2p_l332_2e8e5cea2c_19
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_391)
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_388, value_389, value_393)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_395 = local_t2p_l362_879b73cb89_380
                        value_396 = _Cell(value_395)
                        _stmt_stack[-1].append(value_396)
                        value_397 = _Cell("symbolKeys")
                        _stmt_stack[-1].append(value_397)
                        value_398 = local_t2p_l331_04a0b96ad3_15
                        value_399 = _Cell(value_398)
                        _stmt_stack[-1].append(value_399)
                        value_400 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_396, value_397, value_401)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_403 = local_t2p_l362_879b73cb89_380
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell("keySet")
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell("Set")
                        _stmt_stack[-1].append(value_406)
                        value_407 = _Cell(True)
                        _stmt_stack[-1].append(value_407)
                        value_408 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_406, value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = _Cell(value_408)
                        _stmt_stack[-1].append(value_409)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_410 = local_t2p_l329_66e44cccec_7
                                value_411 = _Cell(value_410)
                                _stmt_stack[-1].append(value_411)
                                value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                                _stmt_stack[-1].append(value_412)
                                value_413 = _Cell(value_412)
                                _stmt_stack[-1].append(value_413)
                                value_414 = _roots.keep(_Vector([value_413], 1))
                                local_t2p_l363_609a962c3d_414 = _roots.bind(_Cell(value_414))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_416 = _roots.keep(local_t2p_l363_609a962c3d_414)
                            value_417 = value_416
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_409, value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_404, value_405, value_420)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_422 = local_t2p_l362_879b73cb89_380
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell("numKeys")
                        _stmt_stack[-1].append(value_424)
                        value_425 = local_t2p_l329_66e44cccec_7
                        value_426 = _Cell(value_425)
                        _stmt_stack[-1].append(value_426)
                        value_427 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = _Cell(value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell("length")
                        _stmt_stack[-1].append(value_429)
                        value_430 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_428, value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = _Cell(value_430)
                        _stmt_stack[-1].append(value_431)
                        value_432 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_423, value_424, value_431)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_433 = local_t2p_l362_879b73cb89_380
                        value_434 = _Cell(value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell("optionalKeys")
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell("Set")
                        _stmt_stack[-1].append(value_436)
                        value_437 = _Cell(True)
                        _stmt_stack[-1].append(value_437)
                        value_438 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_436, value_437)
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_440 = local_t2p_l333_c4a0bbdee7_23
                                value_441 = _Cell(value_440)
                                _stmt_stack[-1].append(value_441)
                                value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441)
                                _stmt_stack[-1].append(value_442)
                                value_443 = _Cell(value_442)
                                _stmt_stack[-1].append(value_443)
                                value_444 = _roots.keep(_Vector([value_443], 1))
                                local_t2p_l364_986e6144f4_444 = _roots.bind(_Cell(value_444))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_446 = _roots.keep(local_t2p_l364_986e6144f4_444)
                            value_447 = value_446
                        value_448 = _Cell(value_447)
                        _stmt_stack[-1].append(value_448)
                        value_449 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_439, value_448)
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_434, value_435, value_450)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_452 = local_t2p_l362_879b73cb89_380
                    value_453 = value_452
                raise _Return(value_453)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_454)
                raise _Return(value_454)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b = False
def fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b, unit_b46ff0af19d6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b:
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ec75a0cc6b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_95370aa36f = False
def fn____npm_cache_packages_e149b34141797f1bdf_95370aa36f(state, local_t2p_l1465_f4a0fcda21_0, local_t2p_l1466_d158c475a8_1, local_t2p_l1467_43e691ddd3_2, local_t2p_l1468_99361554e0_3, local_t2p_l1469_c888454b4f_4, local_t2p_l1470_f9526dd42e_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_95370aa36f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_95370aa36f, unit_2128f912f635, unit_31a6101285ef, unit_978244ecfe9e, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_95370aa36f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_95370aa36f = True
    with state._heap.frame(state, (local_t2p_l1465_f4a0fcda21_0, local_t2p_l1466_d158c475a8_1, local_t2p_l1467_43e691ddd3_2, local_t2p_l1468_99361554e0_3, local_t2p_l1469_c888454b4f_4, local_t2p_l1470_f9526dd42e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1470_f9526dd42e_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_10)
                if value_11:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l1470_f9526dd42e_5.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = local_t2p_l1465_f4a0fcda21_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l1466_d158c475a8_1.get()
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l1467_43e691ddd3_2.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1468_99361554e0_3.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l1469_c888454b4f_4.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        def value_24(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_25 = capture0.get()
                                value_26 = _Cell(value_25)
                                value_27 = capture1.get()
                                value_28 = _storage._copy_e18b50ad06c684(value_27, True)
                                value_29 = _Cell(value_28)
                                value_30 = capture2.get()
                                value_31 = _Cell(value_30)
                                value_32 = capture3.get()
                                value_33 = _Cell(value_32)
                                value_34 = capture4.get()
                                value_35 = _Cell(value_34)
                                return value_24(value_26, value_29, value_31, value_33, value_35)
                            return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_70f7611cf9), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_36 = _roots.keep(value_24(value_15, value_17, value_19, value_21, value_23))
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_13, value_37)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_39 = local_t2p_l1470_f9526dd42e_5.get()
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l1465_f4a0fcda21_0.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l1466_d158c475a8_1.get()
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l1467_43e691ddd3_2.get()
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = local_t2p_l1468_99361554e0_3.get()
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l1469_c888454b4f_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        def value_51(capture0, capture1, capture2, capture3, capture4):
                            def invoke(argument5):
                                return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                            def clone():
                                value_52 = capture0.get()
                                value_53 = _Cell(value_52)
                                value_54 = capture1.get()
                                value_55 = _storage._copy_e18b50ad06c684(value_54, True)
                                value_56 = _Cell(value_55)
                                value_57 = capture2.get()
                                value_58 = _Cell(value_57)
                                value_59 = capture3.get()
                                value_60 = _Cell(value_59)
                                value_61 = capture4.get()
                                value_62 = _Cell(value_61)
                                return value_51(value_53, value_56, value_58, value_60, value_62)
                            return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_a88457bd56), (state, capture0, capture1, capture2, capture3, capture4,))
                        value_63 = _roots.keep(value_51(value_42, value_44, value_46, value_48, value_50))
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_40, value_64)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61(state, local_t2p_l1507_9728d5a870_0, local_t2p_l1508_b6b480bde9_1, local_t2p_l1509_b53483743d_2, local_t2p_l1510_6138a3bfe8_3, local_t2p_l1511_ccf4a2c3c8_4, local_t2p_l1512_9bdb08a4b7_5, local_t2p_l1513_dfad8940a9_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61, unit_15117e683c2d, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_00bd458c61 = True
    with state._heap.frame(state, (local_t2p_l1507_9728d5a870_0, local_t2p_l1508_b6b480bde9_1, local_t2p_l1509_b53483743d_2, local_t2p_l1510_6138a3bfe8_3, local_t2p_l1511_ccf4a2c3c8_4, local_t2p_l1512_9bdb08a4b7_5, local_t2p_l1513_dfad8940a9_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1512_9bdb08a4b7_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1513_dfad8940a9_6.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncCreateCall_4046___db38678a25(state, value_9, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1514_fb6db232c5_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1514_fb6db232c5_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = None
                try:
                    try:
                        _stmt_stack.append([])
                        try:
                            value_16 = local_t2p_l1514_fb6db232c5_12
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = local_t2p_l1507_9728d5a870_0.get()
                            _stmt_stack[-1].append(value_18)
                            value_19 = _Cell(value_18)
                            _stmt_stack[-1].append(value_19)
                            value_20 = local_t2p_l1508_b6b480bde9_1.get()
                            _stmt_stack[-1].append(value_20)
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l1509_b53483743d_2.get()
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l1510_6138a3bfe8_3.get()
                            _stmt_stack[-1].append(value_24)
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1511_ccf4a2c3c8_4.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            def value_28(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5):
                                    return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                                def clone():
                                    value_29 = capture0.get()
                                    value_30 = _Cell(value_29)
                                    value_31 = capture1.get()
                                    value_32 = _storage._copy_e18b50ad06c684(value_31, True)
                                    value_33 = _Cell(value_32)
                                    value_34 = capture2.get()
                                    value_35 = _Cell(value_34)
                                    value_36 = capture3.get()
                                    value_37 = _Cell(value_36)
                                    value_38 = capture4.get()
                                    value_39 = _Cell(value_38)
                                    return value_28(value_30, value_33, value_35, value_37, value_39)
                                return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_40 = _roots.keep(value_28(value_19, value_21, value_23, value_25, value_27))
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncStart_22679____71b9adcd91(state, value_17, value_41)
                            _stmt_stack[-1].append(value_42)
                            raise _Return(value_42)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                    except _Thrown as value_15:
                        if value_15.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l1515_03dadc0f6a_42 = _roots.bind(_Cell(value_15.value))
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l1514_fb6db232c5_12
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l1515_03dadc0f6a_42.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncThrow_13919____035f3d4f67(state, value_45, value_47)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_49 = local_t2p_l1514_fb6db232c5_12
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncResult_8779____c593356314(state, value_50)
                                    _stmt_stack[-1].append(value_51)
                                    raise _Return(value_51)
                                except (_Return, _Thrown) as _stmt_error:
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
                except BaseException as value_15:
                    value_14 = value_15
                if not isinstance(value_14, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_14):
                            pass
                    except BaseException as value_15:
                        value_14 = value_15
                if value_14 is not None:
                    raise value_14
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_232f584d78 = False
def fn____npm_cache_packages_e149b34141797f1bdf_232f584d78(state, local_t2p_l1649_35b3f8847f_0, local_t2p_l1650_2056037574_1, local_t2p_l1651_c6cff4643a_2, local_t2p_l1652_9702237bc9_3, local_t2p_l1653_8a65f493a7_4, local_t2p_l1654_2f434f69d8_5, local_t2p_l1655_2e621b3027_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_232f584d78"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_232f584d78, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_232f584d78:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_232f584d78 = True
    with state._heap.frame(state, (local_t2p_l1649_35b3f8847f_0, local_t2p_l1650_2056037574_1, local_t2p_l1651_c6cff4643a_2, local_t2p_l1652_9702237bc9_3, local_t2p_l1653_8a65f493a7_4, local_t2p_l1654_2f434f69d8_5, local_t2p_l1655_2e621b3027_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1649_35b3f8847f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1650_2056037574_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1651_c6cff4643a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1655_2e621b3027_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1652_9702237bc9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1653_8a65f493a7_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1655_2e621b3027_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_9e14ddccf0(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57(state, local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1, local_t2p_l1666_30135c028e_2, local_t2p_l1667_c06ade3d60_3, local_t2p_l1668_37c393edcf_4, local_t2p_l1669_9d7e7266e5_5, local_t2p_l1670_d1f716a6cc_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57 = True
    with state._heap.frame(state, (local_t2p_l1664_c9faccc141_0, local_t2p_l1665_b144d6a97b_1, local_t2p_l1666_30135c028e_2, local_t2p_l1667_c06ade3d60_3, local_t2p_l1668_37c393edcf_4, local_t2p_l1669_9d7e7266e5_5, local_t2p_l1670_d1f716a6cc_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l1664_c9faccc141_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1665_b144d6a97b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1666_30135c028e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1670_d1f716a6cc_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1667_c06ade3d60_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l1668_37c393edcf_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l1670_d1f716a6cc_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ab7a0f46dc(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5fac06d2fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_5fac06d2fa(state, local_t2p_l1863_e76151f006_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5fac06d2fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fac06d2fa, unit_a28d0c353178, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fac06d2fa:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5fac06d2fa = True
    with state._heap.frame(state, (local_t2p_l1863_e76151f006_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1863_e76151f006_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("value_5598")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1863_e76151f006_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1863_e76151f006_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_8cc905eada(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_8cc905eada, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_8cc905eada), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca4a004be = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ca4a004be(state, local_t2p_l1928_f233828936_0, local_t2p_l1929_4085aa7148_1, local_t2p_l1930_d101fcf8e2_2, local_t2p_l1931_a8be34675c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ca4a004be"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca4a004be, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca4a004be:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ca4a004be = True
    with state._heap.frame(state, (local_t2p_l1928_f233828936_0, local_t2p_l1929_4085aa7148_1, local_t2p_l1930_d101fcf8e2_2, local_t2p_l1931_a8be34675c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1931_a8be34675c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1928_f233828936_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1929_4085aa7148_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1931_a8be34675c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1931_a8be34675c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_661fcc230f(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1272442f65 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1272442f65(state, local_t2p_l2382_e4f1ef2514_0, local_t2p_l2383_20d39dd500_1, local_t2p_l2384_b454300488_2, local_t2p_l2385_29702a686e_3, local_t2p_l2386_da0dc383be_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1272442f65"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1272442f65, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1272442f65:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1272442f65 = True
    with state._heap.frame(state, (local_t2p_l2382_e4f1ef2514_0, local_t2p_l2383_20d39dd500_1, local_t2p_l2384_b454300488_2, local_t2p_l2385_29702a686e_3, local_t2p_l2386_da0dc383be_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2386_da0dc383be_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2387_6edb331aa4_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2387_6edb331aa4_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2387_6edb331aa4_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2387_6edb331aa4_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2386_da0dc383be_4.get()
                                local_t2p_l2388_ad22449c8c_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2388_ad22449c8c_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2389_f3d10a2b0c_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2389_f3d10a2b0c_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                            _stmt_stack[-1].append(value_24)
                                            value_25 = _Cell(value_24)
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                            _stmt_stack[-1].append(value_26)
                                            local_t2p_l2390_aae3da418d_26 = value_26
                                            _roots.scopes[-1].append(local_t2p_l2390_aae3da418d_26)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l2390_aae3da418d_26
                                            value_29 = _Cell(value_28)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = "mac"
                                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = _Cell(value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                            _stmt_stack[-1].append(value_33)
                                            local_t2p_l2391_aae9182ef0_33 = value_33
                                            _roots.scopes[-1].append(local_t2p_l2391_aae9182ef0_33)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_35 = local_t2p_l2390_aae3da418d_26
                                            value_36 = _Cell(value_35)
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = local_t2p_l2391_aae9182ef0_33
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                            _stmt_stack[-1].append(value_39)
                                            local_t2p_l2392_573713d5e5_39 = value_39
                                            _roots.scopes[-1].append(local_t2p_l2392_573713d5e5_39)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_41 = local_t2p_l2392_573713d5e5_39
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l2390_aae3da418d_26
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l2391_aae9182ef0_33
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        def value_47():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_48 = local_t2p_l2386_da0dc383be_4.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = _Cell("delimiter")
                                                    _stmt_stack[-1].append(value_50)
                                                    value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(value_51)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = _roots.keep(_Vector([value_52], 1))
                                                    local_t2p_l2393_83f2ec8e2a_53 = _roots.bind(_Cell(value_53))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_55 = _roots.keep(local_t2p_l2393_83f2ec8e2a_53)
                                                value_56 = value_55
                                            return value_56
                                        value_57 = _roots.keep(value_47())
                                        value_58 = _Cell(value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = value_59
                                    local_t2p_l2394_09b31e8bbe_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l2394_09b31e8bbe_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l2388_ad22449c8c_19
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = local_t2p_l2389_f3d10a2b0c_22
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l2394_09b31e8bbe_60
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(True)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_63, value_65, value_67, value_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_70 = local_t2p_l2394_09b31e8bbe_60
                                value_71 = value_70
                            value_72 = _roots.keep(value_71)
                        value_18 = value_72
                    else:
                        value_73 = local_t2p_l2387_6edb331aa4_9
                        value_18 = value_73
                    value_74 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_75 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_77)
                        value_78 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_76, value_77)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l2395_24c24955ca_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l2395_24c24955ca_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l2395_24c24955ca_78
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = "init"
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_81, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l2396_f7888f7815_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l2396_f7888f7815_85)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_87 = local_t2p_l2395_24c24955ca_78
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = local_t2p_l2396_f7888f7815_85
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_88, value_90)
                        _stmt_stack[-1].append(value_91)
                        local_t2p_l2397_41e4c50039_91 = value_91
                        _roots.scopes[-1].append(local_t2p_l2397_41e4c50039_91)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_93 = local_t2p_l2397_41e4c50039_91
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = local_t2p_l2395_24c24955ca_78
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l2396_f7888f7815_85
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    with _roots.heap.scope_context:
                        try:
                            value_99 = local_t2p_l2385_29702a686e_3.get()
                            value_100 = _Cell(value_99)
                            value_101 = local_t2p_l2386_da0dc383be_4.get()
                            value_102 = _Cell(value_101)
                            value_103 = _Vector([value_100, value_102], 2)
                            local_t2p_l2398_8fbc045fe4_103 = _roots.bind(_Cell(value_103))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_105 = _roots.keep(local_t2p_l2398_8fbc045fe4_103)
                        value_106 = value_105
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_94, value_96, value_98, value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = value_108
            except (_Return, _Thrown) as _stmt_error:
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
                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_110)
                return value_110
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_123b6b21bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_123b6b21bb(state, local_t2p_l2500_fc8fcd43c5_0, local_t2p_l2501_fd99b11bf2_1, local_t2p_l2502_fdcfea9e7c_2, local_t2p_l2503_c261f21df5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_123b6b21bb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_123b6b21bb, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_123b6b21bb:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_123b6b21bb = True
    with state._heap.frame(state, (local_t2p_l2500_fc8fcd43c5_0, local_t2p_l2501_fd99b11bf2_1, local_t2p_l2502_fdcfea9e7c_2, local_t2p_l2503_c261f21df5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2500_fc8fcd43c5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2501_fd99b11bf2_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2503_c261f21df5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_6f28e527ae(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0138ae21bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_0138ae21bb(state, local_t2p_l2512_7a89aa214d_0, local_t2p_l2513_fb6ed2aafc_1, local_t2p_l2514_d404c8bb22_2, local_t2p_l2515_c880718888_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0138ae21bb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0138ae21bb, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0138ae21bb:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0138ae21bb = True
    with state._heap.frame(state, (local_t2p_l2512_7a89aa214d_0, local_t2p_l2513_fb6ed2aafc_1, local_t2p_l2514_d404c8bb22_2, local_t2p_l2515_c880718888_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2513_fb6ed2aafc_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2515_c880718888_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2512_7a89aa214d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2515_c880718888_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_0b777f33f7(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_263e18c6a4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_263e18c6a4(state, local_t2p_l2685_0a225134e0_0, local_t2p_l2686_8b4b91ee4f_1, local_t2p_l2687_833913b5b0_2, local_t2p_l2688_9dd6769180_3, local_t2p_l2689_4888c41ba6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_263e18c6a4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_263e18c6a4, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_263e18c6a4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_263e18c6a4 = True
    with state._heap.frame(state, (local_t2p_l2685_0a225134e0_0, local_t2p_l2686_8b4b91ee4f_1, local_t2p_l2687_833913b5b0_2, local_t2p_l2688_9dd6769180_3, local_t2p_l2689_4888c41ba6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2690_7126d51fa9_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2690_7126d51fa9_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2690_7126d51fa9_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2691_ee8c6adba1_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2691_ee8c6adba1_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2690_7126d51fa9_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2691_ee8c6adba1_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2692_e1e290e3f5_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2692_e1e290e3f5_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2692_e1e290e3f5_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2690_7126d51fa9_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2691_ee8c6adba1_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2688_9dd6769180_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l2689_4888c41ba6_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l2693_d067ca8720_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2693_d067ca8720_34)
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
                        value_41 = local_t2p_l2688_9dd6769180_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2694_94d6806fe5_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2694_94d6806fe5_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = "check"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l2695_12184df097_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2695_12184df097_47)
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
                            value_51 = _Cell("(payload) => {\n        if (isValidJWT(payload.value, def.alg))\n            return;\n        payload.issues.push({\n            code: \"invalid_format\",\n            format: \"jwt\",\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l2688_9dd6769180_3.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l2689_4888c41ba6_4.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            def value_58(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_cf6d888f23(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_59 = capture0.get()
                                    value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                                    value_61 = _Cell(value_60)
                                    value_62 = capture1.get()
                                    value_63 = _storage._copy_e18b50ad06c684(value_62, True)
                                    value_64 = _Cell(value_63)
                                    return value_58(value_61, value_64)
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_cf6d888f23, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_cf6d888f23), (state, capture0, capture1,))
                            value_65 = _roots.keep(value_58(value_55, value_57))
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_66)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l2696_da3bdc5dc8_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l2696_da3bdc5dc8_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l2694_94d6806fe5_44
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l2695_12184df097_47
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l2696_da3bdc5dc8_67
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = _Cell(True)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_70, value_72, value_74, value_75)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_77 = local_t2p_l2696_da3bdc5dc8_67
                        value_78 = value_77
                    value_79 = _roots.keep(value_78)
            except (_Return, _Thrown) as _stmt_error:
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
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_80)
                return value_80
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5279346337 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5279346337(state, local_t2p_l2783_ca3cacd1eb_0, local_t2p_l2784_ded9404392_1, local_t2p_l2785_fac439e9ff_2, local_t2p_l2786_55dffeaa26_3, local_t2p_l2787_f079a6e465_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5279346337"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5279346337, unit_0fd696333616, unit_31a6101285ef, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5279346337:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5279346337 = True
    with state._heap.frame(state, (local_t2p_l2783_ca3cacd1eb_0, local_t2p_l2784_ded9404392_1, local_t2p_l2785_fac439e9ff_2, local_t2p_l2786_55dffeaa26_3, local_t2p_l2787_f079a6e465_4,)) as _roots:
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
                        local_t2p_l2788_78c6117885_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2788_78c6117885_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2788_78c6117885_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2789_79f1c14a75_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2789_79f1c14a75_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2788_78c6117885_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2789_79f1c14a75_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2790_2097b847f2_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2790_2097b847f2_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2790_2097b847f2_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2788_78c6117885_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2789_79f1c14a75_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2786_55dffeaa26_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l2787_f079a6e465_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l2791_6cf931f913_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2791_6cf931f913_34)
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
                        value_41 = local_t2p_l2786_55dffeaa26_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2792_6d9003f2f5_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2792_6d9003f2f5_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = "pattern"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l2793_29f223a44c_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2793_29f223a44c_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("number")
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            local_t2p_l2794_0ab71f0033_54 = value_54
                            _roots.scopes[-1].append(local_t2p_l2794_0ab71f0033_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l2792_6d9003f2f5_44
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l2793_29f223a44c_47
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2794_0ab71f0033_54
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(True)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_57, value_59, value_61, value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = local_t2p_l2794_0ab71f0033_54
                        value_65 = value_64
                    value_66 = _roots.keep(value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_67 = local_t2p_l2786_55dffeaa26_3.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("_zod")
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l2795_9ff50ed9f5_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l2795_9ff50ed9f5_70)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = "parse"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        local_t2p_l2796_53cb465322_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l2796_53cb465322_73)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_75 = _Cell("")
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(2.0)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("(payload, _ctx) => {\n        if (def.coerce)\n            try {\n                payload.value = Number(payload.value);\n            }\n            catch (_) { }\n        const input = payload.value;\n        if (typeof input === \"number\" && !Number.isNaN(input) && Number.isFinite(input)) {\n            return payload;\n        }\n        const received = typeof input === \"number\"\n            ? Number.isNaN(input)\n                ? \"NaN\"\n                : !Number.isFinite(input)\n                    ? String(input)\n                    : undefined\n            : undefined;\n        payload.issues.push({\n            expected: \"number\",\n            code: \"invalid_type\",\n            input,\n            inst,\n            ...(received ? { received } : {}),\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l2786_55dffeaa26_3.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l2787_f079a6e465_4.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            def value_84(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_85 = capture0.get()
                                    value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                                    value_87 = _Cell(value_86)
                                    value_88 = capture1.get()
                                    value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                                    value_90 = _Cell(value_89)
                                    return value_84(value_87, value_90)
                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_dca2dce683), (state, capture0, capture1,))
                            value_91 = _roots.keep(value_84(value_81, value_83))
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_75, value_76, value_77, value_78, value_79, value_92)
                            _stmt_stack[-1].append(value_93)
                            local_t2p_l2797_785b1071ba_93 = value_93
                            _roots.scopes[-1].append(local_t2p_l2797_785b1071ba_93)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l2795_9ff50ed9f5_70
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l2796_53cb465322_73
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l2797_785b1071ba_93
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(True)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_96, value_98, value_100, value_101)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_103 = local_t2p_l2797_785b1071ba_93
                        value_104 = value_103
                    value_105 = _roots.keep(value_104)
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_106)
                return value_106
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3015712ca6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3015712ca6(state, local_t2p_l2815_762c15c3b1_0, local_t2p_l2816_2b9d7cce37_1, local_t2p_l2817_95189fc10e_2, local_t2p_l2818_1ece93c328_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3015712ca6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3015712ca6, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3015712ca6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3015712ca6 = True
    with state._heap.frame(state, (local_t2p_l2815_762c15c3b1_0, local_t2p_l2816_2b9d7cce37_1, local_t2p_l2817_95189fc10e_2, local_t2p_l2818_1ece93c328_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2818_1ece93c328_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2815_762c15c3b1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2816_2b9d7cce37_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2818_1ece93c328_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2818_1ece93c328_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_f02237cddf(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a2bd36384d = False
def fn____npm_cache_packages_e149b34141797f1bdf_a2bd36384d(state, local_t2p_l2921_da523468e0_0, local_t2p_l2922_03dfb49f2b_1, local_t2p_l2923_ad271c2979_2, local_t2p_l2924_edf74d251e_3, local_t2p_l2925_dc1e7ef6a5_4, local_t2p_l2926_6ab9830b34_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a2bd36384d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2bd36384d, unit_232313f05355, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2bd36384d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a2bd36384d = True
    with state._heap.frame(state, (local_t2p_l2921_da523468e0_0, local_t2p_l2922_03dfb49f2b_1, local_t2p_l2923_ad271c2979_2, local_t2p_l2924_edf74d251e_3, local_t2p_l2925_dc1e7ef6a5_4, local_t2p_l2926_6ab9830b34_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("input")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l2927_e8a0277a4c_9 = value_9
                _roots.scopes[-1].append(local_t2p_l2927_e8a0277a4c_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l2927_e8a0277a4c_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2925_dc1e7ef6a5_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("value")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l2927_e8a0277a4c_9
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_22)
                value_24 = value_23
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = "symbol"
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_26, value_29)
                value_31 = value_30
                value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    try:
                        value_35 = local_t2p_l2925_dc1e7ef6a5_4.get()
                        _roots.operands[0].append(value_35)
                        return value_35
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
                        value_36 = local_t2p_l2925_dc1e7ef6a5_4.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("issues")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l2928_99ec78c52f_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l2928_99ec78c52f_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2928_99ec78c52f_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "push"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l2929_f30514be7d_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l2929_f30514be7d_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l2928_99ec78c52f_39
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l2929_f30514be7d_46
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2930_23167ebdff_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l2930_23167ebdff_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l2930_23167ebdff_52
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l2928_99ec78c52f_39
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l2929_f30514be7d_46
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l2931_cfb537b207_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l2931_cfb537b207_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l2931_cfb537b207_60
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("expected")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = "symbol"
                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l2931_cfb537b207_60
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("code")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = "invalid_type"
                                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l2931_cfb537b207_60
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("input")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l2927_e8a0277a4c_9
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_82)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_84 = local_t2p_l2931_cfb537b207_60
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("inst")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = local_t2p_l2921_da523468e0_0.get()
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_85, value_86, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_90 = local_t2p_l2931_cfb537b207_60
                                value_91 = value_90
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _roots.keep(_Vector([value_92], 1))
                            local_t2p_l2932_cf62b6983c_93 = _roots.bind(_Cell(value_93))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_95 = _roots.keep(local_t2p_l2932_cf62b6983c_93)
                        value_96 = value_95
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = value_98
            except (_Return, _Thrown) as _stmt_error:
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
                value_100 = local_t2p_l2925_dc1e7ef6a5_4.get()
                _roots.operands[0].append(value_100)
                return value_100
            finally:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ba9df84a67 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ba9df84a67(state, local_t2p_l3398_792d8bd1de_0, local_t2p_l3399_1233cb1172_1, local_t2p_l3400_32e76cf25c_2, local_t2p_l3401_8f31919b13_3, local_t2p_l3402_2ace61ff1a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ba9df84a67"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba9df84a67, unit_05c5b9600a1d, unit_15117e683c2d, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba9df84a67:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba9df84a67 = True
    with state._heap.frame(state, (local_t2p_l3398_792d8bd1de_0, local_t2p_l3399_1233cb1172_1, local_t2p_l3400_32e76cf25c_2, local_t2p_l3401_8f31919b13_3, local_t2p_l3402_2ace61ff1a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("memo")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l3403_788eb3bf76_8 = value_8
                _roots.scopes[-1].append(local_t2p_l3403_788eb3bf76_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l3404_2dad1aeb62_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l3404_2dad1aeb62_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l3404_2dad1aeb62_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "init"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l3405_f997643c6c_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l3405_f997643c6c_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l3404_2dad1aeb62_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l3405_f997643c6c_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l3406_c12c44ca88_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l3406_c12c44ca88_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l3406_c12c44ca88_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l3404_2dad1aeb62_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l3405_f997643c6c_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l3401_8f31919b13_3.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l3402_2ace61ff1a_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l3407_f5d51500ec_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l3407_f5d51500ec_38)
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
                value_45 = local_t2p_l3403_788eb3bf76_8
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("globalConfig")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("memoizer")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l3403_788eb3bf76_8
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l3408_40c663f92a_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l3408_40c663f92a_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l3408_40c663f92a_60
                    value_63 = value_62.tag
                    value_64 = value_63 == 0
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l3408_40c663f92a_60
                        value_67 = value_66.tag
                        value_68 = value_67 == 1
                        value_65 = value_68
                    if value_65:
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_70)
                        value_69 = value_70
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = local_t2p_l3408_40c663f92a_60
                                local_t2p_l3409_a6a836600f_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l3409_a6a836600f_71)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l3409_a6a836600f_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = "attach"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l3410_43978669da_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l3410_43978669da_78)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l3409_a6a836600f_71
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l3410_43978669da_78
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l3411_f8a4dfd30d_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l3411_f8a4dfd30d_84)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_86 = local_t2p_l3411_f8a4dfd30d_84
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l3409_a6a836600f_71
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l3410_43978669da_78
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                try:
                                    value_92 = local_t2p_l3401_8f31919b13_3.get()
                                    value_93 = _Cell(value_92)
                                    value_94 = _Vector([value_93], 1)
                                    local_t2p_l3412_b398baef69_94 = _roots.bind(_Cell(value_94))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = _roots.keep(local_t2p_l3412_b398baef69_94)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = value_99
                        value_69 = value_100
                    value_101 = _roots.keep(value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_102 = local_t2p_l3401_8f31919b13_3.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("_zod")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l3413_019533262e_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l3413_019533262e_105)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_107 = "parse"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                        local_t2p_l3414_fd6500aaad_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l3414_fd6500aaad_108)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = _Cell("")
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(2.0)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell("(payload, ctx) => {\n        const input = payload.value;\n        if (!Array.isArray(input)) {\n            payload.issues.push({\n                expected: \"array\",\n                code: \"invalid_type\",\n                input,\n                inst,\n            });\n            return payload;\n        }\n        payload.value = memo ? memo.alloc(inst, payload, Array(input.length), ctx) : Array(input.length);\n        const proms = [];\n        const abortEarly = ctx?.abortEarly;\n        for (let i = 0; i < input.length; i++) {\n            const item = input[i];\n            const result = def.element._zod.run({\n                value: item,\n                issues: [],\n            }, ctx);\n            if (result instanceof Promise) {\n                proms.push(result.then((result) => handleArrayResult(result, payload, i)));\n            }\n            else {\n                handleArrayResult(result, payload, i);\n                // the element's payload is authoritative here, since handleArrayResult forwards every issue; an object's is not, because it drops a failed absent optional\n                if (abortEarly && result.issues.length !== 0 && util.aborted(result))\n                    break;\n            }\n        }\n        if (proms.length) {\n            return Promise.all(proms).then(() => payload);\n        }\n        return payload; //handleArrayResultsAsync(parseResults, final);\n    }")
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(False)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(True)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l3401_8f31919b13_3.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l3402_2ace61ff1a_4.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l3403_788eb3bf76_8
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            def value_121(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_122 = capture0.get()
                                    value_123 = _storage._copy_e18b50ad06c684(value_122, True)
                                    value_124 = _Cell(value_123)
                                    value_125 = capture1.get()
                                    value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                                    value_127 = _Cell(value_126)
                                    value_128 = capture2.get()
                                    value_129 = _Cell(value_128)
                                    return value_121(value_124, value_127, value_129)
                                return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e), (state, capture0, capture1, capture2,))
                            value_130 = _roots.keep(value_121(value_116, value_118, value_120))
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_110, value_111, value_112, value_113, value_114, value_131)
                            _stmt_stack[-1].append(value_132)
                            local_t2p_l3415_db84b79d22_132 = value_132
                            _roots.scopes[-1].append(local_t2p_l3415_db84b79d22_132)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_134 = local_t2p_l3413_019533262e_105
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l3414_fd6500aaad_108
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l3415_db84b79d22_132
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(True)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_135, value_137, value_139, value_140)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_142 = local_t2p_l3415_db84b79d22_132
                        value_143 = value_142
                    value_144 = _roots.keep(value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:30563")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("capSize")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(2.0)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("function capSize(inst, size) {\n    const caps = util.sizeCaps(inst._zod.def.checks);\n    if (!caps.length)\n        return;\n    const cap = Math.min(...caps.map((c) => c[0]));\n    const parse = inst._zod.parse;\n    inst._zod.parse = (payload, ctx) => {\n        const n = size(payload.value);\n        if (n > cap && !ctx?.skipChecks && ctx?.direction !== \"backward\") {\n            for (const [max, ch] of util.sizeCaps(inst._zod.def.checks)) {\n                if (n > max && ch._zod.def.when(payload)) {\n                    const start = payload.issues.length;\n                    ch._zod.check(payload);\n                    // the value is still the raw input, so no later check may read it\n                    payload.issues[start].continue = false;\n                    util.attachSchema(payload.issues, start, inst);\n                    return payload;\n                }\n            }\n        }\n        return parse(payload, ctx);\n    };\n}")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(True)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(True)
                _stmt_stack[-1].append(value_150)
                def value_151():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_151()
                    return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2), (state, ))
                value_152 = _roots.keep(value_151())
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_145, value_146, value_147, value_148, value_149, value_150, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l3401_8f31919b13_3.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = state.global____npm_cache_packages_e149b34141797f1bdf_c6264a7830.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell("arraySize")
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _roots.keep(_Vector([value_159, value_164], 2))
                        local_t2p_l3416_442bdf858d_165 = _roots.bind(_Cell(value_165))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_167 = _roots.keep(local_t2p_l3416_442bdf858d_165)
                    value_168 = value_167
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("capSize")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(True)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_155, value_157, value_169, value_170, value_171)
                _stmt_stack[-1].append(value_172)
            except (_Return, _Thrown) as _stmt_error:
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
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_173)
                return value_173
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_babec75e42 = False
def fn____npm_cache_packages_e149b34141797f1bdf_babec75e42(state, local_t2p_l3527_7d4eef1602_0, local_t2p_l3528_9cb06596b3_1, local_t2p_l3529_5a998bea3f_2, local_t2p_l3530_97c4372161_3, local_t2p_l3531_6901c8c4f6_4, local_t2p_l3532_2f2c2e7d45_5, local_t2p_l3533_c798d17733_6, local_t2p_l3534_16c797a44f_7, local_t2p_l3535_8cdb4e2d8a_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_babec75e42"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_babec75e42, unit_232313f05355, unit_571c9e1ba29a, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_babec75e42:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_babec75e42 = True
    with state._heap.frame(state, (local_t2p_l3527_7d4eef1602_0, local_t2p_l3528_9cb06596b3_1, local_t2p_l3529_5a998bea3f_2, local_t2p_l3530_97c4372161_3, local_t2p_l3531_6901c8c4f6_4, local_t2p_l3532_2f2c2e7d45_5, local_t2p_l3533_c798d17733_6, local_t2p_l3534_16c797a44f_7, local_t2p_l3535_8cdb4e2d8a_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:33556")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("handlePropertyResult")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(6.0)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("function handlePropertyResult(result, final, key, input, optin, optout) {\n    const isPresent = key in input;\n    const isOptionalOut = optout === \"optional\";\n    // The middle rung means \"absence permitted, nothing supplied in its place\", so an absent key contributes nothing — whatever the schema made of `undefined` is invented, not substituted. Only `optional` reaches this with a value: `defaulted` substitutes, and a schema that isn't optional-out has to keep the key.\n    if (!isPresent && isOptionalOut && optin === \"optional\") {\n        return;\n    }\n    if (result.issues.length) {\n        // For optional-in/out schemas, ignore errors on absent keys.\n        if (optin !== undefined && isOptionalOut && !isPresent) {\n            return;\n        }\n        final.issues.push(...util.prefixIssues(key, result.issues));\n    }\n    if (!isPresent && optin === undefined) {\n        if (!result.issues.length) {\n            final.issues.push({\n                code: \"invalid_type\",\n                expected: \"nonoptional\",\n                input: undefined,\n                path: [key],\n            });\n        }\n        return;\n    }\n    if (result.value === undefined) {\n        if (isPresent || (optin === \"defaulted\" && !isOptionalOut)) {\n            final.value[key] = undefined;\n        }\n    }\n    else {\n        final.value[key] = result.value;\n    }\n}")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                def value_16():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_16()
                    return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa), (state, ))
                value_17 = _roots.keep(value_16())
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_10, value_11, value_12, value_13, value_14, value_15, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l3535_8cdb4e2d8a_8.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l3527_7d4eef1602_0.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l3529_5a998bea3f_2.get()
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = local_t2p_l3528_9cb06596b3_1.get()
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l3530_97c4372161_3.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = local_t2p_l3531_6901c8c4f6_4.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_24, value_26, value_28, value_32, value_36, value_40], 6))
                        local_t2p_l3536_e96ab14ec1_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l3536_e96ab14ec1_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell("handlePropertyResult")
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(True)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_20, value_22, value_45, value_46, value_47)
                _stmt_stack[-1].append(value_48)
                _roots.operands[0].append(value_48)
                return value_48
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c = False
def fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c(state, local_t2p_l3955_8a8e7a6926_0, local_t2p_l3956_267d56f0a1_1, local_t2p_l3957_33d20604dc_2, local_t2p_l3958_6094eb2180_3, local_t2p_l3959_19b7942f9d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3f2a39e42c = True
    with state._heap.frame(state, (local_t2p_l3955_8a8e7a6926_0, local_t2p_l3956_267d56f0a1_1, local_t2p_l3957_33d20604dc_2, local_t2p_l3958_6094eb2180_3, local_t2p_l3959_19b7942f9d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3955_8a8e7a6926_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3959_19b7942f9d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3956_267d56f0a1_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3957_33d20604dc_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3959_19b7942f9d_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_86ffb929cc(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_745e420d65 = False
def fn____npm_cache_packages_e149b34141797f1bdf_745e420d65(state, local_t2p_l4000_3044614cec_0, local_t2p_l4001_1b599e42f1_1, local_t2p_l4002_990dbf0348_2, local_t2p_l4003_dbf1d8ee0a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_745e420d65"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_745e420d65, unit_4232b63ffcb1, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_745e420d65:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_745e420d65 = True
    with state._heap.frame(state, (local_t2p_l4000_3044614cec_0, local_t2p_l4001_1b599e42f1_1, local_t2p_l4002_990dbf0348_2, local_t2p_l4003_dbf1d8ee0a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l4003_dbf1d8ee0a_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("def")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("options")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4004_caf91903fd_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4004_caf91903fd_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l4004_caf91903fd_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "some"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4005_6fb07e0453_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4005_6fb07e0453_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l4004_caf91903fd_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4005_6fb07e0453_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4006_57ce7a561d_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4006_57ce7a561d_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l4006_57ce7a561d_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4004_caf91903fd_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4005_6fb07e0453_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(1.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("(o) => o._zod.optout === \"optional\"")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            def value_37():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_36e4f0c1ae(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_37()
                                return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_36e4f0c1ae, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_36e4f0c1ae), (state, ))
                            value_38 = _roots.keep(value_37())
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_32, value_33, value_34, value_35, value_36, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l4007_d9d2f253e9_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l4007_d9d2f253e9_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    value_52 = "optional"
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                    _stmt_stack[-1].append(value_53)
                    value_51 = value_53
                else:
                    value_54 = _Cell("undefined")
                    _stmt_stack[-1].append(value_54)
                    value_55 = _Cell(True)
                    _stmt_stack[-1].append(value_55)
                    value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_54, value_55)
                    _stmt_stack[-1].append(value_56)
                    value_51 = value_56
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c2610ca04 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c2610ca04(state, local_t2p_l4032_d1822dac58_0, local_t2p_l4033_de467397e7_1, local_t2p_l4034_243144205d_2, local_t2p_l4035_c0d797d6c3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c2610ca04"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c2610ca04, unit_4232b63ffcb1, unit_4d89f1d7a209, unit_571c9e1ba29a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c2610ca04:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c2610ca04 = True
    with state._heap.frame(state, (local_t2p_l4032_d1822dac58_0, local_t2p_l4033_de467397e7_1, local_t2p_l4034_243144205d_2, local_t2p_l4035_c0d797d6c3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l4035_c0d797d6c3_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("def")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("options")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4036_88f0d5de92_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4036_88f0d5de92_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l4036_88f0d5de92_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "every"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4037_228cf01aed_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4037_228cf01aed_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l4036_88f0d5de92_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4037_228cf01aed_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4038_ef8d4a3a99_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4038_ef8d4a3a99_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l4038_ef8d4a3a99_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4036_88f0d5de92_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4037_228cf01aed_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(1.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("(o) => o._zod.values")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            def value_37():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_37()
                                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52), (state, ))
                            value_38 = _roots.keep(value_37())
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_32, value_33, value_34, value_35, value_36, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l4039_d88dae1636_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l4039_d88dae1636_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    _stmt_stack.append([])
                    try:
                        value_51 = _Cell("Set")
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(True)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_51, value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_55 = local_t2p_l4035_c0d797d6c3_3.get()
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _Cell(value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = _Cell("def")
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = _Cell("options")
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                                        _stmt_stack[-1].append(value_61)
                                        local_t2p_l4040_4a9909cdee_61 = value_61
                                        _roots.scopes[-1].append(local_t2p_l4040_4a9909cdee_61)
                                    with _roots.heap.statement_context:
                                        value_63 = local_t2p_l4040_4a9909cdee_61
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = "flatMap"
                                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_64, value_67)
                                        _stmt_stack[-1].append(value_68)
                                        local_t2p_l4041_0ab93b487e_68 = value_68
                                        _roots.scopes[-1].append(local_t2p_l4041_0ab93b487e_68)
                                    with _roots.heap.statement_context:
                                        value_70 = local_t2p_l4040_4a9909cdee_61
                                        value_71 = _Cell(value_70)
                                        _stmt_stack[-1].append(value_71)
                                        value_72 = local_t2p_l4041_0ab93b487e_68
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_71, value_73)
                                        _stmt_stack[-1].append(value_74)
                                        local_t2p_l4042_2cf130ce05_74 = value_74
                                        _roots.scopes[-1].append(local_t2p_l4042_2cf130ce05_74)
                                    value_76 = local_t2p_l4042_2cf130ce05_74
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = local_t2p_l4040_4a9909cdee_61
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = local_t2p_l4041_0ab93b487e_68
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_82 = _Cell("")
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_83)
                                            value_84 = _Cell("(option) => Array.from(option._zod.values)")
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = _Cell(False)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell(True)
                                            _stmt_stack[-1].append(value_86)
                                            def value_87():
                                                def invoke(argument0, argument1, argument2, argument3):
                                                    return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_b6657953c4(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                def clone():
                                                    return value_87()
                                                return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_b6657953c4, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_b6657953c4), (state, ))
                                            value_88 = _roots.keep(value_87())
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_82, value_83, value_84, value_85, value_86, value_89)
                                            _stmt_stack[-1].append(value_90)
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _roots.keep(_Vector([value_91], 1))
                                            local_t2p_l4043_2984959a69_92 = _roots.bind(_Cell(value_92))
                                        value_94 = _roots.keep(local_t2p_l4043_2984959a69_92)
                                        value_95 = value_94
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_77, value_79, value_81, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = value_97
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _roots.keep(_Vector([value_99], 1))
                                local_t2p_l4044_0da2cf608d_100 = _roots.bind(_Cell(value_100))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_102 = _roots.keep(local_t2p_l4044_0da2cf608d_100)
                            value_103 = value_102
                        value_104 = _Cell(value_103)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_54, value_104)
                        _stmt_stack[-1].append(value_105)
                        _roots.operands[0].append(value_105)
                        return value_105
                    except (_Return, _Thrown) as _stmt_error:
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
                value_106 = _Cell("undefined")
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(True)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_106, value_107)
                _stmt_stack[-1].append(value_108)
                _roots.operands[0].append(value_108)
                return value_108
            except (_Return, _Thrown) as _stmt_error:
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
                value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_109)
                return value_109
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4632e9a34a = False
def fn____npm_cache_packages_e149b34141797f1bdf_4632e9a34a(state, local_t2p_l4107_f3efcf7733_0, local_t2p_l4108_5a8e364a50_1, local_t2p_l4109_22995f6435_2, local_t2p_l4110_f551861b4f_3, local_t2p_l4111_7483a19298_4, local_t2p_l4112_7305eacbac_5, local_t2p_l4113_f7281a916c_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4632e9a34a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4632e9a34a, unit_232313f05355, unit_31bab27ef392, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4632e9a34a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4632e9a34a = True
    with state._heap.frame(state, (local_t2p_l4107_f3efcf7733_0, local_t2p_l4108_5a8e364a50_1, local_t2p_l4109_22995f6435_2, local_t2p_l4110_f551861b4f_3, local_t2p_l4111_7483a19298_4, local_t2p_l4112_7305eacbac_5, local_t2p_l4113_f7281a916c_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:47242")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("handleUnionResults")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(4.0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("function handleUnionResults(results, final, inst, ctx) {\n    for (const result of results) {\n        if (result.issues.length === 0) {\n            final.value = result.value;\n            return final;\n        }\n    }\n    const nonaborted = results.filter((r) => !util.aborted(r));\n    if (nonaborted.length === 1) {\n        final.value = nonaborted[0].value;\n        return nonaborted[0];\n    }\n    final.issues.push({\n        code: \"invalid_union\",\n        input: final.value,\n        inst,\n        errors: results.map((result) => result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config()))),\n    });\n    return final;\n}")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_4b5652e141(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_14()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_4b5652e141, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_4b5652e141), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l4113_f7281a916c_6.get()
                        value_22 = _Cell(value_21)
                        value_23 = local_t2p_l4108_5a8e364a50_1.get()
                        value_24 = _Cell(value_23)
                        value_25 = local_t2p_l4107_f3efcf7733_0.get()
                        value_26 = _Cell(value_25)
                        value_27 = local_t2p_l4109_22995f6435_2.get()
                        value_28 = _Cell(value_27)
                        value_29 = _Vector([value_22, value_24, value_26, value_28], 4)
                        local_t2p_l4114_4c8fe9d139_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l4114_4c8fe9d139_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("handleUnionResults")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_33, value_34, value_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_87ac858f07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_87ac858f07(state, local_t2p_l4204_c571535157_0, local_t2p_l4205_92b1be2e19_1, local_t2p_l4206_a283c9cde2_2, local_t2p_l4207_6dbb198d4e_3, local_t2p_l4208_f232ab0629_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_87ac858f07"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_87ac858f07, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_87ac858f07:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_87ac858f07 = True
    with state._heap.frame(state, (local_t2p_l4204_c571535157_0, local_t2p_l4205_92b1be2e19_1, local_t2p_l4206_a283c9cde2_2, local_t2p_l4207_6dbb198d4e_3, local_t2p_l4208_f232ab0629_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l4209_5df677d5dc_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l4209_5df677d5dc_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l4209_5df677d5dc_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "finalizeIssue"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l4210_8eb89fc7f6_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l4210_8eb89fc7f6_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l4209_5df677d5dc_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l4210_8eb89fc7f6_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l4211_5453d717e4_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l4211_5453d717e4_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l4211_5453d717e4_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l4209_5df677d5dc_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l4210_8eb89fc7f6_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l4208_f232ab0629_4.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l4204_c571535157_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l4212_8622373f0d_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l4212_8622373f0d_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l4212_8622373f0d_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = "config"
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l4213_33d4b6fa6a_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l4213_33d4b6fa6a_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l4212_8622373f0d_35
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l4213_33d4b6fa6a_42
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l4214_b4eea198d3_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l4214_b4eea198d3_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = local_t2p_l4214_b4eea198d3_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l4212_8622373f0d_35
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l4213_33d4b6fa6a_42
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = _Vector([], 0)
                                        local_t2p_l4215_4ac742d6ca_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_58 = _roots.keep(local_t2p_l4215_4ac742d6ca_56)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _roots.keep(_Vector([value_30, value_32, value_63], 3))
                            local_t2p_l4216_bfb09e4f81_64 = _roots.bind(_Cell(value_64))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = _roots.keep(local_t2p_l4216_bfb09e4f81_64)
                        value_67 = value_66
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                _roots.operands[0].append(value_70)
                return value_70
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_162edce581 = False
def fn____npm_cache_packages_e149b34141797f1bdf_162edce581(state, local_t2p_l4545_71001a932d_0, local_t2p_l4546_84a7710207_1, local_t2p_l4547_27a8baf139_2, local_t2p_l4548_213da3da23_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_162edce581"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_162edce581, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_162edce581:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_162edce581 = True
    with state._heap.frame(state, (local_t2p_l4545_71001a932d_0, local_t2p_l4546_84a7710207_1, local_t2p_l4547_27a8baf139_2, local_t2p_l4548_213da3da23_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4546_84a7710207_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4548_213da3da23_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4545_71001a932d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4548_213da3da23_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4548_213da3da23_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4548_213da3da23_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_69b4d7ba09(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d19d9dba0c = False
def fn____npm_cache_packages_e149b34141797f1bdf_d19d9dba0c(state, local_t2p_l4609_b3f8ebca38_0, local_t2p_l4610_3d3381b811_1, local_t2p_l4611_036d9dce60_2, local_t2p_l4612_d9919790f0_3, local_t2p_l4613_84994d9651_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d19d9dba0c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d19d9dba0c, unit_2128f912f635, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d19d9dba0c:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d19d9dba0c = True
    with state._heap.frame(state, (local_t2p_l4609_b3f8ebca38_0, local_t2p_l4610_3d3381b811_1, local_t2p_l4611_036d9dce60_2, local_t2p_l4612_d9919790f0_3, local_t2p_l4613_84994d9651_4,)) as _roots:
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
                        local_t2p_l4614_7c32e4cda6_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l4614_7c32e4cda6_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l4614_7c32e4cda6_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l4615_6a4951bd6d_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l4615_6a4951bd6d_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l4614_7c32e4cda6_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l4615_6a4951bd6d_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l4616_e4a51e279d_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l4616_e4a51e279d_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l4616_e4a51e279d_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l4614_7c32e4cda6_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4615_6a4951bd6d_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l4612_d9919790f0_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l4613_84994d9651_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l4617_cb2ec1ab44_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l4617_cb2ec1ab44_34)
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
                        value_41 = local_t2p_l4612_d9919790f0_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l4618_0a6ab0e3f9_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l4618_0a6ab0e3f9_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l4619_8bab494d31_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l4619_8bab494d31_47)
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
                            value_51 = _Cell("(payload, ctx) => {\n        const input = payload.value;\n        const left = def.left._zod.run({ value: input, issues: [] }, ctx);\n        const right = def.right._zod.run({ value: input, issues: [] }, ctx);\n        const async = left instanceof Promise || right instanceof Promise;\n        if (async) {\n            return Promise.all([left, right]).then(([left, right]) => {\n                return handleIntersectionResults(payload, left, right);\n            });\n        }\n        return handleIntersectionResults(payload, left, right);\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l4613_84994d9651_4.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            def value_56(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_57 = capture0.get()
                                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                    value_59 = _Cell(value_58)
                                    return value_56(value_59)
                                return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_077431d8cd), (state, capture0,))
                            value_60 = _roots.keep(value_56(value_55))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l4620_aa81388377_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l4620_aa81388377_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l4618_0a6ab0e3f9_44
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l4619_8bab494d31_47
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l4620_aa81388377_62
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
                        value_72 = local_t2p_l4620_aa81388377_62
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7(state, local_t2p_l4724_758725c720_0, local_t2p_l4725_7d960173f0_1, local_t2p_l4726_8af02f2e54_2, local_t2p_l4727_73f2625afe_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6ad3e1c6e7 = True
    with state._heap.frame(state, (local_t2p_l4724_758725c720_0, local_t2p_l4725_7d960173f0_1, local_t2p_l4726_8af02f2e54_2, local_t2p_l4727_73f2625afe_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4727_73f2625afe_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4724_758725c720_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4725_7d960173f0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4727_73f2625afe_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_e9aa41aaae(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7(state, local_t2p_l4728_4fdbf548cf_0, local_t2p_l4729_cc0ab9f29b_1, local_t2p_l4730_6f5120717c_2, local_t2p_l4731_feb7db64f0_3, local_t2p_l4732_9245e6a536_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e40b691b7 = True
    with state._heap.frame(state, (local_t2p_l4728_4fdbf548cf_0, local_t2p_l4729_cc0ab9f29b_1, local_t2p_l4730_6f5120717c_2, local_t2p_l4731_feb7db64f0_3, local_t2p_l4732_9245e6a536_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l4728_4fdbf548cf_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("keys")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l4733_556c14d419_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l4733_556c14d419_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l4733_556c14d419_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "includes"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l4734_5075ec64ed_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l4734_5075ec64ed_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l4733_556c14d419_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l4734_5075ec64ed_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l4735_bd2a78f63c_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l4735_bd2a78f63c_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l4735_bd2a78f63c_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l4733_556c14d419_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l4734_5075ec64ed_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        try:
                            value_32 = local_t2p_l4732_9245e6a536_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_33], 1)
                            local_t2p_l4736_8b8f904f16_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l4736_8b8f904f16_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_283f719fca = False
def fn____npm_cache_packages_e149b34141797f1bdf_283f719fca(state, local_t2p_l4778_4b204f269c_0, local_t2p_l4779_728625f88f_1, local_t2p_l4780_c1b2209cdb_2, local_t2p_l4781_71c76fa4be_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_283f719fca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_283f719fca, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_283f719fca:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_283f719fca = True
    with state._heap.frame(state, (local_t2p_l4778_4b204f269c_0, local_t2p_l4779_728625f88f_1, local_t2p_l4780_c1b2209cdb_2, local_t2p_l4781_71c76fa4be_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4779_728625f88f_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4781_71c76fa4be_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4778_4b204f269c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4781_71c76fa4be_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4781_71c76fa4be_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l4781_71c76fa4be_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l4781_71c76fa4be_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l4781_71c76fa4be_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_bc06de535c(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_26d57d0fd2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_26d57d0fd2(state, local_t2p_l5009_ad4d669024_0, local_t2p_l5010_0cf52266be_1, local_t2p_l5011_2b5bc73e3e_2, local_t2p_l5012_227c044196_3, local_t2p_l5013_7840464934_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_26d57d0fd2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_26d57d0fd2, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_26d57d0fd2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_26d57d0fd2 = True
    with state._heap.frame(state, (local_t2p_l5009_ad4d669024_0, local_t2p_l5010_0cf52266be_1, local_t2p_l5011_2b5bc73e3e_2, local_t2p_l5012_227c044196_3, local_t2p_l5013_7840464934_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5009_ad4d669024_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5013_7840464934_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5010_0cf52266be_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5011_2b5bc73e3e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5013_7840464934_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_3f3b8e6fec(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e6dc52ab5b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e6dc52ab5b(state, local_t2p_l5344_f4246a6df0_0, local_t2p_l5345_dfe133b351_1, local_t2p_l5346_eff1dfa518_2, local_t2p_l5347_dd817ad968_3, local_t2p_l5348_7156c1bea7_4, local_t2p_l5349_83377689f0_5, local_t2p_l5350_4a07e22c8c_6, local_t2p_l5351_a676dfa5e4_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6dc52ab5b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6dc52ab5b, unit_15117e683c2d, unit_232313f05355, unit_27fa1200fdb8, unit_31bab27ef392, unit_3d0c4d3b503e, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6dc52ab5b:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6dc52ab5b = True
    with state._heap.frame(state, (local_t2p_l5344_f4246a6df0_0, local_t2p_l5345_dfe133b351_1, local_t2p_l5346_eff1dfa518_2, local_t2p_l5347_dd817ad968_3, local_t2p_l5348_7156c1bea7_4, local_t2p_l5349_83377689f0_5, local_t2p_l5350_4a07e22c8c_6, local_t2p_l5351_a676dfa5e4_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("input")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l5352_5ca7c58104_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("proms")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l5353_d39918aefa_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("abortEarly")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l5354_0211d10576_19 = _roots.bind(_Cell(value_19))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("seen")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l5355_532a5712cb_23 = _roots.bind(_Cell(value_23))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l5352_5ca7c58104_11.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l5350_4a07e22c8c_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("value")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = local_t2p_l5352_5ca7c58104_11.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("Map")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_36, value_40)
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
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
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l5350_4a07e22c8c_6.get()
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("issues")
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                                _stmt_stack[-1].append(value_54)
                                local_t2p_l5356_fb27fe4469_54 = value_54
                                _roots.scopes[-1].append(local_t2p_l5356_fb27fe4469_54)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_56 = local_t2p_l5356_fb27fe4469_54
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = "push"
                                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                                _stmt_stack[-1].append(value_61)
                                local_t2p_l5357_fd85f1ecdc_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l5357_fd85f1ecdc_61)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_63 = local_t2p_l5356_fb27fe4469_54
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l5357_fd85f1ecdc_61
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                                _stmt_stack[-1].append(value_67)
                                local_t2p_l5358_869f1b07d6_67 = value_67
                                _roots.scopes[-1].append(local_t2p_l5358_869f1b07d6_67)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_69 = local_t2p_l5358_869f1b07d6_67
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l5356_fb27fe4469_54
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l5357_fd85f1ecdc_61
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_75 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_75)
                                            local_t2p_l5359_4e81b7e6ae_75 = value_75
                                            _roots.scopes[-1].append(local_t2p_l5359_4e81b7e6ae_75)
                                        with _roots.heap.statement_context:
                                            value_77 = local_t2p_l5359_4e81b7e6ae_75
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell("expected")
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = "map"
                                            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_78, value_79, value_82)
                                        with _roots.heap.statement_context:
                                            value_84 = local_t2p_l5359_4e81b7e6ae_75
                                            value_85 = _Cell(value_84)
                                            _stmt_stack[-1].append(value_85)
                                            value_86 = _Cell("code")
                                            _stmt_stack[-1].append(value_86)
                                            value_87 = "invalid_type"
                                            value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                            _stmt_stack[-1].append(value_88)
                                            value_89 = _Cell(value_88)
                                            _stmt_stack[-1].append(value_89)
                                            value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_85, value_86, value_89)
                                        with _roots.heap.statement_context:
                                            value_91 = local_t2p_l5359_4e81b7e6ae_75
                                            value_92 = _Cell(value_91)
                                            _stmt_stack[-1].append(value_92)
                                            value_93 = _Cell("input")
                                            _stmt_stack[-1].append(value_93)
                                            value_94 = local_t2p_l5352_5ca7c58104_11.get()
                                            _stmt_stack[-1].append(value_94)
                                            value_95 = _Cell(value_94)
                                            _stmt_stack[-1].append(value_95)
                                            value_96 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_95)
                                            _stmt_stack[-1].append(value_96)
                                            value_97 = _Cell(value_96)
                                            _stmt_stack[-1].append(value_97)
                                            value_98 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_92, value_93, value_97)
                                        with _roots.heap.statement_context:
                                            value_99 = local_t2p_l5359_4e81b7e6ae_75
                                            value_100 = _Cell(value_99)
                                            _stmt_stack[-1].append(value_100)
                                            value_101 = _Cell("inst")
                                            _stmt_stack[-1].append(value_101)
                                            value_102 = local_t2p_l5344_f4246a6df0_0.get()
                                            _stmt_stack[-1].append(value_102)
                                            value_103 = _Cell(value_102)
                                            _stmt_stack[-1].append(value_103)
                                            value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_100, value_101, value_103)
                                        value_105 = local_t2p_l5359_4e81b7e6ae_75
                                        value_106 = value_105
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _roots.keep(_Vector([value_107], 1))
                                    local_t2p_l5360_c6fa0303af_108 = _roots.bind(_Cell(value_108))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_110 = _roots.keep(local_t2p_l5360_c6fa0303af_108)
                                value_111 = value_110
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = value_113
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l5350_4a07e22c8c_6.get()
                        _stmt_stack[-1].append(value_115)
                        raise _Return(value_115)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_116 = local_t2p_l5353_d39918aefa_15.get()
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                with _roots.heap.scope_context:
                    try:
                        value_118 = _Vector([], 0)
                        local_t2p_l5361_a9dfc09665_118 = _roots.bind(_Cell(value_118))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_120 = _roots.keep(local_t2p_l5361_a9dfc09665_118)
                    value_121 = value_120
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_117, value_124)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = local_t2p_l5350_4a07e22c8c_6.get()
                        local_t2p_l5362_04d49c2f7f_126 = value_126
                        _roots.scopes[-1].append(local_t2p_l5362_04d49c2f7f_126)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_128 = "value"
                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_128,))
                        local_t2p_l5363_802d5c9629_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l5363_802d5c9629_129)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_131 = local_t2p_l5346_eff1dfa518_2.get()
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_134)
                            if value_135:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_137 = local_t2p_l5346_eff1dfa518_2.get()
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                        _stmt_stack[-1].append(value_139)
                                        local_t2p_l5364_da830f4043_139 = value_139
                                        _roots.scopes[-1].append(local_t2p_l5364_da830f4043_139)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_141 = local_t2p_l5364_da830f4043_139
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = "alloc"
                                        value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_142, value_145)
                                        _stmt_stack[-1].append(value_146)
                                        local_t2p_l5365_0a5b38e574_146 = value_146
                                        _roots.scopes[-1].append(local_t2p_l5365_0a5b38e574_146)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_148 = local_t2p_l5364_da830f4043_139
                                        value_149 = _Cell(value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = local_t2p_l5365_0a5b38e574_146
                                        value_151 = _Cell(value_150)
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_149, value_151)
                                        _stmt_stack[-1].append(value_152)
                                        local_t2p_l5366_c4aabee191_152 = value_152
                                        _roots.scopes[-1].append(local_t2p_l5366_c4aabee191_152)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_154 = local_t2p_l5366_c4aabee191_152
                                    value_155 = _Cell(value_154)
                                    _stmt_stack[-1].append(value_155)
                                    value_156 = local_t2p_l5364_da830f4043_139
                                    value_157 = _Cell(value_156)
                                    _stmt_stack[-1].append(value_157)
                                    value_158 = local_t2p_l5365_0a5b38e574_146
                                    value_159 = _Cell(value_158)
                                    _stmt_stack[-1].append(value_159)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_160 = local_t2p_l5344_f4246a6df0_0.get()
                                            _stmt_stack[-1].append(value_160)
                                            value_161 = _Cell(value_160)
                                            _stmt_stack[-1].append(value_161)
                                            value_162 = local_t2p_l5350_4a07e22c8c_6.get()
                                            _stmt_stack[-1].append(value_162)
                                            value_163 = _Cell(value_162)
                                            _stmt_stack[-1].append(value_163)
                                            value_164 = _Cell("Map")
                                            _stmt_stack[-1].append(value_164)
                                            value_165 = _Cell(True)
                                            _stmt_stack[-1].append(value_165)
                                            value_166 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_164, value_165)
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = _Cell(value_166)
                                            _stmt_stack[-1].append(value_167)
                                            def value_168():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_169 = _Vector([], 0)
                                                        local_t2p_l5367_c836ffb1b1_169 = _roots.bind(_Cell(value_169))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_171 = _roots.keep(local_t2p_l5367_c836ffb1b1_169)
                                                    value_172 = value_171
                                                return value_172
                                            value_173 = _roots.keep(value_168())
                                            value_174 = _Cell(value_173)
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_167, value_174)
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = local_t2p_l5351_a676dfa5e4_7.get()
                                            _stmt_stack[-1].append(value_177)
                                            value_178 = _Cell(value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = _roots.keep(_Vector([value_161, value_163, value_176, value_178], 4))
                                            local_t2p_l5368_0c873d958f_179 = _roots.bind(_Cell(value_179))
                                        value_181 = _roots.keep(local_t2p_l5368_0c873d958f_179)
                                        value_182 = value_181
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_155, value_157, value_159, value_183)
                                    _stmt_stack[-1].append(value_184)
                                    value_185 = value_184
                                value_136 = value_185
                            else:
                                value_186 = _Cell("Map")
                                _stmt_stack[-1].append(value_186)
                                value_187 = _Cell(True)
                                _stmt_stack[-1].append(value_187)
                                value_188 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_186, value_187)
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                with _roots.heap.scope_context:
                                    try:
                                        value_190 = _Vector([], 0)
                                        local_t2p_l5369_6675462c3f_190 = _roots.bind(_Cell(value_190))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_192 = _roots.keep(local_t2p_l5369_6675462c3f_190)
                                    value_193 = value_192
                                value_194 = _Cell(value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_189, value_194)
                                _stmt_stack[-1].append(value_195)
                                value_136 = value_195
                            local_t2p_l5370_f938e91573_195 = value_136
                            _roots.scopes[-1].append(local_t2p_l5370_f938e91573_195)
                        _stmt_stack.append([])
                        try:
                            value_197 = local_t2p_l5362_04d49c2f7f_126
                            value_198 = _Cell(value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = local_t2p_l5363_802d5c9629_129
                            value_200 = _Cell(value_199)
                            _stmt_stack[-1].append(value_200)
                            value_201 = local_t2p_l5370_f938e91573_195
                            value_202 = _Cell(value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(True)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_198, value_200, value_202, value_203)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_205 = local_t2p_l5370_f938e91573_195
                        value_206 = value_205
                    value_207 = _roots.keep(value_206)
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l5354_0211d10576_19.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                with _roots.heap.scope_context:
                    try:
                        value_210 = local_t2p_l5351_a676dfa5e4_7.get()
                        local_t2p_l5371_f6e9d98aa7_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l5371_f6e9d98aa7_210)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_212 = local_t2p_l5371_f6e9d98aa7_210
                    value_213 = value_212.tag
                    value_214 = value_213 == 0
                    value_215 = value_214
                    if not value_214:
                        value_216 = local_t2p_l5371_f6e9d98aa7_210
                        value_217 = value_216.tag
                        value_218 = value_217 == 1
                        value_215 = value_218
                    if value_215:
                        value_220 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_220)
                        value_219 = value_220
                    else:
                        value_221 = local_t2p_l5371_f6e9d98aa7_210
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell("abortEarly")
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_222, value_223)
                        _stmt_stack[-1].append(value_224)
                        value_219 = value_224
                    value_225 = _roots.keep(value_219)
                value_226 = _Cell(value_225)
                _stmt_stack[-1].append(value_226)
                value_227 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_226)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_228 = local_t2p_l5355_532a5712cb_23.get()
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(value_228)
                _stmt_stack[-1].append(value_229)
                value_230 = local_t2p_l5350_4a07e22c8c_6.get()
                _stmt_stack[-1].append(value_230)
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = _Cell("issues")
                _stmt_stack[-1].append(value_232)
                value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_231, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell("length")
                _stmt_stack[-1].append(value_235)
                value_236 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_234, value_235)
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_229, value_237)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_239 = local_t2p_l5352_5ca7c58104_11.get()
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_240)
                        _stmt_stack[-1].append(value_241)
                        value_242 = _Cell(value_241)
                        _stmt_stack[-1].append(value_242)
                        value_243 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_242)
                        _stmt_stack[-1].append(value_243)
                        local_t2p_l5372_3da81c91ac_243 = _roots.bind(_Cell(value_243))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_245 = local_t2p_l5372_3da81c91ac_243.get()
                        _stmt_stack[-1].append(value_245)
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell(0.0)
                        _stmt_stack[-1].append(value_247)
                        value_248 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_246, value_247)
                        local_t2p_l5373_f4e7180563_248 = value_248
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_250 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_252 = local_t2p_l5373_f4e7180563_248
                                            value_253 = value_252 >= 0.0
                                            value_254 = value_253
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_254:
                                            break
                                        try:
                                            def value_255():
                                                nonlocal local_t2p_l5373_f4e7180563_248
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_256 = local_t2p_l5372_3da81c91ac_243.get()
                                                        _stmt_stack[-1].append(value_256)
                                                        value_257 = _Cell(value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = local_t2p_l5373_f4e7180563_248
                                                        value_259 = _Cell(value_258)
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_257, value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        value_261 = _Cell(value_260)
                                                        _stmt_stack[-1].append(value_261)
                                                        value_262 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_261)
                                                        _stmt_stack[-1].append(value_262)
                                                        local_t2p_l5374_946acae98f_262 = _roots.bind(_Cell(value_262))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l5375_9e8e09907a_263 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_265 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_267 = local_t2p_l5374_946acae98f_262.get()
                                                                            _stmt_stack[-1].append(value_267)
                                                                            value_268 = _Cell(value_267)
                                                                            _stmt_stack[-1].append(value_268)
                                                                            value_269 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_269)
                                                                            value_270 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_268, value_269)
                                                                            _stmt_stack[-1].append(value_270)
                                                                            local_t2p_l5375_9e8e09907a_263.value = value_270
                                                                    except _Thrown as value_266:
                                                                        if value_266.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l5376_76e6fea4d4_270 = _roots.bind(_Cell(value_266.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_272 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_274():
                                                                                                nonlocal local_t2p_l5373_f4e7180563_248
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_275 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_277 = local_t2p_l5374_946acae98f_262.get()
                                                                                                                _stmt_stack[-1].append(value_277)
                                                                                                                value_278 = _Cell(value_277)
                                                                                                                _stmt_stack[-1].append(value_278)
                                                                                                                value_279 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_278)
                                                                                                        except _Thrown as value_276:
                                                                                                            if value_276.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l5377_0de2e29741_279 = _roots.bind(_Cell(value_276.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_276:
                                                                                                        value_275 = value_276
                                                                                                    if not isinstance(value_275, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_275):
                                                                                                                pass
                                                                                                        except BaseException as value_276:
                                                                                                            value_275 = value_276
                                                                                                    if value_275 is not None:
                                                                                                        raise value_275
                                                                                            value_274()
                                                                                        except _Thrown as value_273:
                                                                                            if value_273.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l5378_23d4caefc0_280 = _roots.bind(_Cell(value_273.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_273:
                                                                                        value_272 = value_273
                                                                                    if not isinstance(value_272, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_272):
                                                                                                pass
                                                                                        except BaseException as value_273:
                                                                                            value_272 = value_273
                                                                                    if value_272 is not None:
                                                                                        raise value_272
                                                                                with _roots.heap.statement_context:
                                                                                    value_282 = local_t2p_l5376_76e6fea4d4_270.get()
                                                                                    _stmt_stack[-1].append(value_282)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_282, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_266:
                                                                    value_265 = value_266
                                                                if not isinstance(value_265, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_265):
                                                                            pass
                                                                    except BaseException as value_266:
                                                                        value_265 = value_266
                                                                if value_265 is not None:
                                                                    raise value_265
                                                            value_283 = local_t2p_l5375_9e8e09907a_263.get()
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = value_283
                                                        local_t2p_l5379_88369b755d_284 = value_284
                                                        _roots.scopes[-1].append(local_t2p_l5379_88369b755d_284)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l5380_7fc0ae54f1_285 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_287 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_289 = local_t2p_l5374_946acae98f_262.get()
                                                                            _stmt_stack[-1].append(value_289)
                                                                            value_290 = _Cell(value_289)
                                                                            _stmt_stack[-1].append(value_290)
                                                                            value_291 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_291)
                                                                            value_292 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_290, value_291)
                                                                            _stmt_stack[-1].append(value_292)
                                                                            local_t2p_l5380_7fc0ae54f1_285.value = value_292
                                                                    except _Thrown as value_288:
                                                                        if value_288.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l5381_9ab2b8f0df_292 = _roots.bind(_Cell(value_288.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_294 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_296():
                                                                                                nonlocal local_t2p_l5373_f4e7180563_248
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_297 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_299 = local_t2p_l5374_946acae98f_262.get()
                                                                                                                _stmt_stack[-1].append(value_299)
                                                                                                                value_300 = _Cell(value_299)
                                                                                                                _stmt_stack[-1].append(value_300)
                                                                                                                value_301 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_300)
                                                                                                        except _Thrown as value_298:
                                                                                                            if value_298.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l5382_f8011f2eae_301 = _roots.bind(_Cell(value_298.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_298:
                                                                                                        value_297 = value_298
                                                                                                    if not isinstance(value_297, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_297):
                                                                                                                pass
                                                                                                        except BaseException as value_298:
                                                                                                            value_297 = value_298
                                                                                                    if value_297 is not None:
                                                                                                        raise value_297
                                                                                            value_296()
                                                                                        except _Thrown as value_295:
                                                                                            if value_295.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l5383_76819c04da_302 = _roots.bind(_Cell(value_295.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_295:
                                                                                        value_294 = value_295
                                                                                    if not isinstance(value_294, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_294):
                                                                                                pass
                                                                                        except BaseException as value_295:
                                                                                            value_294 = value_295
                                                                                    if value_294 is not None:
                                                                                        raise value_294
                                                                                with _roots.heap.statement_context:
                                                                                    value_304 = local_t2p_l5381_9ab2b8f0df_292.get()
                                                                                    _stmt_stack[-1].append(value_304)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_304, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_288:
                                                                    value_287 = value_288
                                                                if not isinstance(value_287, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_287):
                                                                            pass
                                                                    except BaseException as value_288:
                                                                        value_287 = value_288
                                                                if value_287 is not None:
                                                                    raise value_287
                                                            value_305 = local_t2p_l5380_7fc0ae54f1_285.get()
                                                            _stmt_stack[-1].append(value_305)
                                                            value_306 = value_305
                                                        local_t2p_l5384_2295b5960c_306 = value_306
                                                        _roots.scopes[-1].append(local_t2p_l5384_2295b5960c_306)
                                                    with _roots.heap.statement_context:
                                                        value_308 = local_t2p_l5374_946acae98f_262.get()
                                                        _stmt_stack[-1].append(value_308)
                                                        value_309 = _Cell(value_308)
                                                        _stmt_stack[-1].append(value_309)
                                                        value_310 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_310)
                                                        value_311 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_309, value_310)
                                                    with _roots.heap.statement_context:
                                                        value_312 = _Cell("keyResult")
                                                        _stmt_stack[-1].append(value_312)
                                                        value_313 = _Cell(False)
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_312, value_313)
                                                        _stmt_stack[-1].append(value_314)
                                                        local_t2p_l5385_538ccb5541_314 = _roots.bind(_Cell(value_314))
                                                    with _roots.heap.statement_context:
                                                        value_316 = _Cell("valueResult")
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell(False)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_316, value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        local_t2p_l5386_5b32a9e919_318 = _roots.bind(_Cell(value_318))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_320 = local_t2p_l5354_0211d10576_19.get()
                                                                _stmt_stack[-1].append(value_320)
                                                                value_321 = _Cell(value_320)
                                                                _stmt_stack[-1].append(value_321)
                                                                value_322 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_321)
                                                                _stmt_stack[-1].append(value_322)
                                                                local_t2p_l5387_a49ad027fc_322 = value_322
                                                                _roots.scopes[-1].append(local_t2p_l5387_a49ad027fc_322)
                                                            value_324 = local_t2p_l5387_a49ad027fc_322
                                                            value_325 = _Cell(value_324)
                                                            _stmt_stack[-1].append(value_325)
                                                            value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_325)
                                                            if value_326:
                                                                value_328 = local_t2p_l5350_4a07e22c8c_6.get()
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_330)
                                                                value_331 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_329, value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = _Cell("length")
                                                                _stmt_stack[-1].append(value_333)
                                                                value_334 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_332, value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = _Cell(value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = local_t2p_l5355_532a5712cb_23.get()
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = _Cell(value_336)
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = _Cell(value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                value_340 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_335, value_339)
                                                                value_341 = not (value_340)
                                                                value_342 = value_341
                                                                value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_342,))
                                                                _stmt_stack[-1].append(value_343)
                                                                value_327 = value_343
                                                            else:
                                                                value_344 = local_t2p_l5387_a49ad027fc_322
                                                                value_327 = value_344
                                                            value_345 = _roots.keep(value_327)
                                                        value_346 = _Cell(value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_346)
                                                        if value_347:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_348 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                        _stmt_stack[-1].append(value_348)
                                                                        value_349 = _Cell(value_348)
                                                                        _stmt_stack[-1].append(value_349)
                                                                        value_350 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_349)
                                                                        _stmt_stack[-1].append(value_350)
                                                                        local_t2p_l5388_60de08638a_350 = value_350
                                                                        _roots.scopes[-1].append(local_t2p_l5388_60de08638a_350)
                                                                    with _roots.heap.statement_context:
                                                                        value_352 = local_t2p_l5388_60de08638a_350
                                                                        value_353 = _Cell(value_352)
                                                                        _stmt_stack[-1].append(value_353)
                                                                        value_354 = "aborted"
                                                                        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
                                                                        _stmt_stack[-1].append(value_355)
                                                                        value_356 = _Cell(value_355)
                                                                        _stmt_stack[-1].append(value_356)
                                                                        value_357 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_353, value_356)
                                                                        _stmt_stack[-1].append(value_357)
                                                                        local_t2p_l5389_ddedd06b0d_357 = value_357
                                                                        _roots.scopes[-1].append(local_t2p_l5389_ddedd06b0d_357)
                                                                    with _roots.heap.statement_context:
                                                                        value_359 = local_t2p_l5388_60de08638a_350
                                                                        value_360 = _Cell(value_359)
                                                                        _stmt_stack[-1].append(value_360)
                                                                        value_361 = local_t2p_l5389_ddedd06b0d_357
                                                                        value_362 = _Cell(value_361)
                                                                        _stmt_stack[-1].append(value_362)
                                                                        value_363 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_360, value_362)
                                                                        _stmt_stack[-1].append(value_363)
                                                                        local_t2p_l5390_d278c46623_363 = value_363
                                                                        _roots.scopes[-1].append(local_t2p_l5390_d278c46623_363)
                                                                    value_365 = local_t2p_l5390_d278c46623_363
                                                                    value_366 = _Cell(value_365)
                                                                    _stmt_stack[-1].append(value_366)
                                                                    value_367 = local_t2p_l5388_60de08638a_350
                                                                    value_368 = _Cell(value_367)
                                                                    _stmt_stack[-1].append(value_368)
                                                                    value_369 = local_t2p_l5389_ddedd06b0d_357
                                                                    value_370 = _Cell(value_369)
                                                                    _stmt_stack[-1].append(value_370)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_371 = local_t2p_l5350_4a07e22c8c_6.get()
                                                                            _stmt_stack[-1].append(value_371)
                                                                            value_372 = _Cell(value_371)
                                                                            _stmt_stack[-1].append(value_372)
                                                                            value_373 = local_t2p_l5355_532a5712cb_23.get()
                                                                            _stmt_stack[-1].append(value_373)
                                                                            value_374 = _Cell(value_373)
                                                                            _stmt_stack[-1].append(value_374)
                                                                            value_375 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_374)
                                                                            _stmt_stack[-1].append(value_375)
                                                                            value_376 = _Cell(value_375)
                                                                            _stmt_stack[-1].append(value_376)
                                                                            value_377 = _roots.keep(_Vector([value_372, value_376], 2))
                                                                            local_t2p_l5391_79fe76cb5c_377 = _roots.bind(_Cell(value_377))
                                                                        value_379 = _roots.keep(local_t2p_l5391_79fe76cb5c_377)
                                                                        value_380 = value_379
                                                                    value_381 = _Cell(value_380)
                                                                    _stmt_stack[-1].append(value_381)
                                                                    value_382 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_366, value_368, value_370, value_381)
                                                                    _stmt_stack[-1].append(value_382)
                                                                    value_383 = value_382
                                                                value_384 = _Cell(value_383)
                                                                _stmt_stack[-1].append(value_384)
                                                                value_385 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_384)
                                                                if value_385:
                                                                    with _roots.heap.statement_context:
                                                                        raise _Break()
                                                                else:
                                                                    pass
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_386 = local_t2p_l5350_4a07e22c8c_6.get()
                                                                            _stmt_stack[-1].append(value_386)
                                                                            value_387 = _Cell(value_386)
                                                                            _stmt_stack[-1].append(value_387)
                                                                            value_388 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_388)
                                                                            value_389 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_387, value_388)
                                                                            _stmt_stack[-1].append(value_389)
                                                                            value_390 = _Cell(value_389)
                                                                            _stmt_stack[-1].append(value_390)
                                                                            value_391 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_391)
                                                                            value_392 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_390, value_391)
                                                                            _stmt_stack[-1].append(value_392)
                                                                            local_t2p_l5392_2205f78db0_392 = value_392
                                                                            _roots.scopes[-1].append(local_t2p_l5392_2205f78db0_392)
                                                                        with _roots.heap.statement_context:
                                                                            value_394 = local_t2p_l5355_532a5712cb_23.get()
                                                                            _stmt_stack[-1].append(value_394)
                                                                            value_395 = _Cell(value_394)
                                                                            _stmt_stack[-1].append(value_395)
                                                                            value_396 = local_t2p_l5392_2205f78db0_392
                                                                            value_397 = _Cell(value_396)
                                                                            _stmt_stack[-1].append(value_397)
                                                                            value_398 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_395, value_397)
                                                                        value_399 = local_t2p_l5392_2205f78db0_392
                                                                        value_400 = value_399
                                                                    value_401 = _roots.keep(value_400)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_402 = local_t2p_l5385_538ccb5541_314.get()
                                                        _stmt_stack[-1].append(value_402)
                                                        value_403 = _Cell(value_402)
                                                        _stmt_stack[-1].append(value_403)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_404 = local_t2p_l5345_dfe133b351_1.get()
                                                                _stmt_stack[-1].append(value_404)
                                                                value_405 = _Cell(value_404)
                                                                _stmt_stack[-1].append(value_405)
                                                                value_406 = _Cell("keyType")
                                                                _stmt_stack[-1].append(value_406)
                                                                value_407 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_405, value_406)
                                                                _stmt_stack[-1].append(value_407)
                                                                value_408 = _Cell(value_407)
                                                                _stmt_stack[-1].append(value_408)
                                                                value_409 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_409)
                                                                value_410 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_408, value_409)
                                                                _stmt_stack[-1].append(value_410)
                                                                local_t2p_l5393_f2612dc4ca_410 = value_410
                                                                _roots.scopes[-1].append(local_t2p_l5393_f2612dc4ca_410)
                                                            with _roots.heap.statement_context:
                                                                value_412 = local_t2p_l5393_f2612dc4ca_410
                                                                value_413 = _Cell(value_412)
                                                                _stmt_stack[-1].append(value_413)
                                                                value_414 = "run"
                                                                value_415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_414,))
                                                                _stmt_stack[-1].append(value_415)
                                                                value_416 = _Cell(value_415)
                                                                _stmt_stack[-1].append(value_416)
                                                                value_417 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_413, value_416)
                                                                _stmt_stack[-1].append(value_417)
                                                                local_t2p_l5394_ed45a0499f_417 = value_417
                                                                _roots.scopes[-1].append(local_t2p_l5394_ed45a0499f_417)
                                                            with _roots.heap.statement_context:
                                                                value_419 = local_t2p_l5393_f2612dc4ca_410
                                                                value_420 = _Cell(value_419)
                                                                _stmt_stack[-1].append(value_420)
                                                                value_421 = local_t2p_l5394_ed45a0499f_417
                                                                value_422 = _Cell(value_421)
                                                                _stmt_stack[-1].append(value_422)
                                                                value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_420, value_422)
                                                                _stmt_stack[-1].append(value_423)
                                                                local_t2p_l5395_08a1fa7216_423 = value_423
                                                                _roots.scopes[-1].append(local_t2p_l5395_08a1fa7216_423)
                                                            value_425 = local_t2p_l5395_08a1fa7216_423
                                                            value_426 = _Cell(value_425)
                                                            _stmt_stack[-1].append(value_426)
                                                            value_427 = local_t2p_l5393_f2612dc4ca_410
                                                            value_428 = _Cell(value_427)
                                                            _stmt_stack[-1].append(value_428)
                                                            value_429 = local_t2p_l5394_ed45a0499f_417
                                                            value_430 = _Cell(value_429)
                                                            _stmt_stack[-1].append(value_430)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_431 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_431)
                                                                            local_t2p_l5396_bd98f7e079_431 = value_431
                                                                            _roots.scopes[-1].append(local_t2p_l5396_bd98f7e079_431)
                                                                        with _roots.heap.statement_context:
                                                                            value_433 = local_t2p_l5396_bd98f7e079_431
                                                                            value_434 = _Cell(value_433)
                                                                            _stmt_stack[-1].append(value_434)
                                                                            value_435 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_435)
                                                                            value_436 = local_t2p_l5379_88369b755d_284
                                                                            value_437 = _Cell(value_436)
                                                                            _stmt_stack[-1].append(value_437)
                                                                            value_438 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_434, value_435, value_437)
                                                                        with _roots.heap.statement_context:
                                                                            value_439 = local_t2p_l5396_bd98f7e079_431
                                                                            value_440 = _Cell(value_439)
                                                                            _stmt_stack[-1].append(value_440)
                                                                            value_441 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_441)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_442 = _Vector([], 0)
                                                                                    local_t2p_l5397_63087eb68a_442 = _roots.bind(_Cell(value_442))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_444 = _roots.keep(local_t2p_l5397_63087eb68a_442)
                                                                                value_445 = value_444
                                                                            value_446 = _Cell(value_445)
                                                                            _stmt_stack[-1].append(value_446)
                                                                            value_447 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_446)
                                                                            _stmt_stack[-1].append(value_447)
                                                                            value_448 = _Cell(value_447)
                                                                            _stmt_stack[-1].append(value_448)
                                                                            value_449 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_440, value_441, value_448)
                                                                        value_450 = local_t2p_l5396_bd98f7e079_431
                                                                        value_451 = value_450
                                                                    value_452 = _Cell(value_451)
                                                                    _stmt_stack[-1].append(value_452)
                                                                    value_453 = local_t2p_l5351_a676dfa5e4_7.get()
                                                                    _stmt_stack[-1].append(value_453)
                                                                    value_454 = _Cell(value_453)
                                                                    _stmt_stack[-1].append(value_454)
                                                                    value_455 = _roots.keep(_Vector([value_452, value_454], 2))
                                                                    local_t2p_l5398_f9e606f104_455 = _roots.bind(_Cell(value_455))
                                                                value_457 = _roots.keep(local_t2p_l5398_f9e606f104_455)
                                                                value_458 = value_457
                                                            value_459 = _Cell(value_458)
                                                            _stmt_stack[-1].append(value_459)
                                                            value_460 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_426, value_428, value_430, value_459)
                                                            _stmt_stack[-1].append(value_460)
                                                            value_461 = value_460
                                                        value_462 = _Cell(value_461)
                                                        _stmt_stack[-1].append(value_462)
                                                        value_463 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_403, value_462)
                                                    with _roots.heap.statement_context:
                                                        value_464 = local_t2p_l5386_5b32a9e919_318.get()
                                                        _stmt_stack[-1].append(value_464)
                                                        value_465 = _Cell(value_464)
                                                        _stmt_stack[-1].append(value_465)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_466 = local_t2p_l5345_dfe133b351_1.get()
                                                                _stmt_stack[-1].append(value_466)
                                                                value_467 = _Cell(value_466)
                                                                _stmt_stack[-1].append(value_467)
                                                                value_468 = _Cell("valueType")
                                                                _stmt_stack[-1].append(value_468)
                                                                value_469 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_467, value_468)
                                                                _stmt_stack[-1].append(value_469)
                                                                value_470 = _Cell(value_469)
                                                                _stmt_stack[-1].append(value_470)
                                                                value_471 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_471)
                                                                value_472 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_470, value_471)
                                                                _stmt_stack[-1].append(value_472)
                                                                local_t2p_l5399_12657310e2_472 = value_472
                                                                _roots.scopes[-1].append(local_t2p_l5399_12657310e2_472)
                                                            with _roots.heap.statement_context:
                                                                value_474 = local_t2p_l5399_12657310e2_472
                                                                value_475 = _Cell(value_474)
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = "run"
                                                                value_477 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_476,))
                                                                _stmt_stack[-1].append(value_477)
                                                                value_478 = _Cell(value_477)
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_475, value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                local_t2p_l5400_d6adce28d5_479 = value_479
                                                                _roots.scopes[-1].append(local_t2p_l5400_d6adce28d5_479)
                                                            with _roots.heap.statement_context:
                                                                value_481 = local_t2p_l5399_12657310e2_472
                                                                value_482 = _Cell(value_481)
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = local_t2p_l5400_d6adce28d5_479
                                                                value_484 = _Cell(value_483)
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_482, value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                local_t2p_l5401_7dca04b3ea_485 = value_485
                                                                _roots.scopes[-1].append(local_t2p_l5401_7dca04b3ea_485)
                                                            value_487 = local_t2p_l5401_7dca04b3ea_485
                                                            value_488 = _Cell(value_487)
                                                            _stmt_stack[-1].append(value_488)
                                                            value_489 = local_t2p_l5399_12657310e2_472
                                                            value_490 = _Cell(value_489)
                                                            _stmt_stack[-1].append(value_490)
                                                            value_491 = local_t2p_l5400_d6adce28d5_479
                                                            value_492 = _Cell(value_491)
                                                            _stmt_stack[-1].append(value_492)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_493 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                            _stmt_stack[-1].append(value_493)
                                                                            local_t2p_l5402_5a0717fd74_493 = value_493
                                                                            _roots.scopes[-1].append(local_t2p_l5402_5a0717fd74_493)
                                                                        with _roots.heap.statement_context:
                                                                            value_495 = local_t2p_l5402_5a0717fd74_493
                                                                            value_496 = _Cell(value_495)
                                                                            _stmt_stack[-1].append(value_496)
                                                                            value_497 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_497)
                                                                            value_498 = local_t2p_l5384_2295b5960c_306
                                                                            value_499 = _Cell(value_498)
                                                                            _stmt_stack[-1].append(value_499)
                                                                            value_500 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_496, value_497, value_499)
                                                                        with _roots.heap.statement_context:
                                                                            value_501 = local_t2p_l5402_5a0717fd74_493
                                                                            value_502 = _Cell(value_501)
                                                                            _stmt_stack[-1].append(value_502)
                                                                            value_503 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_503)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_504 = _Vector([], 0)
                                                                                    local_t2p_l5403_0e5704b1fc_504 = _roots.bind(_Cell(value_504))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_506 = _roots.keep(local_t2p_l5403_0e5704b1fc_504)
                                                                                value_507 = value_506
                                                                            value_508 = _Cell(value_507)
                                                                            _stmt_stack[-1].append(value_508)
                                                                            value_509 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_508)
                                                                            _stmt_stack[-1].append(value_509)
                                                                            value_510 = _Cell(value_509)
                                                                            _stmt_stack[-1].append(value_510)
                                                                            value_511 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_502, value_503, value_510)
                                                                        value_512 = local_t2p_l5402_5a0717fd74_493
                                                                        value_513 = value_512
                                                                    value_514 = _Cell(value_513)
                                                                    _stmt_stack[-1].append(value_514)
                                                                    value_515 = local_t2p_l5351_a676dfa5e4_7.get()
                                                                    _stmt_stack[-1].append(value_515)
                                                                    value_516 = _Cell(value_515)
                                                                    _stmt_stack[-1].append(value_516)
                                                                    value_517 = _roots.keep(_Vector([value_514, value_516], 2))
                                                                    local_t2p_l5404_0330b41095_517 = _roots.bind(_Cell(value_517))
                                                                value_519 = _roots.keep(local_t2p_l5404_0330b41095_517)
                                                                value_520 = value_519
                                                            value_521 = _Cell(value_520)
                                                            _stmt_stack[-1].append(value_521)
                                                            value_522 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_488, value_490, value_492, value_521)
                                                            _stmt_stack[-1].append(value_522)
                                                            value_523 = value_522
                                                        value_524 = _Cell(value_523)
                                                        _stmt_stack[-1].append(value_524)
                                                        value_525 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_465, value_524)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_526 = local_t2p_l5385_538ccb5541_314.get()
                                                                _stmt_stack[-1].append(value_526)
                                                                value_527 = _Cell(value_526)
                                                                _stmt_stack[-1].append(value_527)
                                                                value_528 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_527)
                                                                _stmt_stack[-1].append(value_528)
                                                                value_529 = _Cell(value_528)
                                                                _stmt_stack[-1].append(value_529)
                                                                value_530 = _Cell("Promise")
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = _Cell(True)
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_530, value_531)
                                                                _stmt_stack[-1].append(value_532)
                                                                value_533 = _Cell(value_532)
                                                                _stmt_stack[-1].append(value_533)
                                                                value_534 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_529, value_533)
                                                                value_535 = value_534
                                                                value_536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_535,))
                                                                _stmt_stack[-1].append(value_536)
                                                                local_t2p_l5405_f35f4adf76_536 = value_536
                                                                _roots.scopes[-1].append(local_t2p_l5405_f35f4adf76_536)
                                                            value_538 = local_t2p_l5405_f35f4adf76_536
                                                            value_539 = _Cell(value_538)
                                                            _stmt_stack[-1].append(value_539)
                                                            value_540 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_539)
                                                            if value_540:
                                                                value_542 = local_t2p_l5405_f35f4adf76_536
                                                                value_541 = value_542
                                                            else:
                                                                value_543 = local_t2p_l5386_5b32a9e919_318.get()
                                                                _stmt_stack[-1].append(value_543)
                                                                value_544 = _Cell(value_543)
                                                                _stmt_stack[-1].append(value_544)
                                                                value_545 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_544)
                                                                _stmt_stack[-1].append(value_545)
                                                                value_546 = _Cell(value_545)
                                                                _stmt_stack[-1].append(value_546)
                                                                value_547 = _Cell("Promise")
                                                                _stmt_stack[-1].append(value_547)
                                                                value_548 = _Cell(True)
                                                                _stmt_stack[-1].append(value_548)
                                                                value_549 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_547, value_548)
                                                                _stmt_stack[-1].append(value_549)
                                                                value_550 = _Cell(value_549)
                                                                _stmt_stack[-1].append(value_550)
                                                                value_551 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_546, value_550)
                                                                value_552 = value_551
                                                                value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_552,))
                                                                _stmt_stack[-1].append(value_553)
                                                                value_541 = value_553
                                                            value_554 = _roots.keep(value_541)
                                                        value_555 = _Cell(value_554)
                                                        _stmt_stack[-1].append(value_555)
                                                        value_556 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_555)
                                                        if value_556:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_557 = local_t2p_l5353_d39918aefa_15.get()
                                                                        _stmt_stack[-1].append(value_557)
                                                                        value_558 = _Cell(value_557)
                                                                        _stmt_stack[-1].append(value_558)
                                                                        value_559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_558)
                                                                        _stmt_stack[-1].append(value_559)
                                                                        local_t2p_l5406_cfa1b8bb64_559 = value_559
                                                                        _roots.scopes[-1].append(local_t2p_l5406_cfa1b8bb64_559)
                                                                    with _roots.heap.statement_context:
                                                                        value_561 = local_t2p_l5406_cfa1b8bb64_559
                                                                        value_562 = _Cell(value_561)
                                                                        _stmt_stack[-1].append(value_562)
                                                                        value_563 = "push"
                                                                        value_564 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_563,))
                                                                        _stmt_stack[-1].append(value_564)
                                                                        value_565 = _Cell(value_564)
                                                                        _stmt_stack[-1].append(value_565)
                                                                        value_566 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_562, value_565)
                                                                        _stmt_stack[-1].append(value_566)
                                                                        local_t2p_l5407_60d74f8c91_566 = value_566
                                                                        _roots.scopes[-1].append(local_t2p_l5407_60d74f8c91_566)
                                                                    with _roots.heap.statement_context:
                                                                        value_568 = local_t2p_l5406_cfa1b8bb64_559
                                                                        value_569 = _Cell(value_568)
                                                                        _stmt_stack[-1].append(value_569)
                                                                        value_570 = local_t2p_l5407_60d74f8c91_566
                                                                        value_571 = _Cell(value_570)
                                                                        _stmt_stack[-1].append(value_571)
                                                                        value_572 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_569, value_571)
                                                                        _stmt_stack[-1].append(value_572)
                                                                        local_t2p_l5408_ba7120f8e0_572 = value_572
                                                                        _roots.scopes[-1].append(local_t2p_l5408_ba7120f8e0_572)
                                                                    value_574 = local_t2p_l5408_ba7120f8e0_572
                                                                    value_575 = _Cell(value_574)
                                                                    _stmt_stack[-1].append(value_575)
                                                                    value_576 = local_t2p_l5406_cfa1b8bb64_559
                                                                    value_577 = _Cell(value_576)
                                                                    _stmt_stack[-1].append(value_577)
                                                                    value_578 = local_t2p_l5407_60d74f8c91_566
                                                                    value_579 = _Cell(value_578)
                                                                    _stmt_stack[-1].append(value_579)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_580 = _Cell("Promise")
                                                                                            _stmt_stack[-1].append(value_580)
                                                                                            value_581 = _Cell(True)
                                                                                            _stmt_stack[-1].append(value_581)
                                                                                            value_582 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_580, value_581)
                                                                                            _stmt_stack[-1].append(value_582)
                                                                                            local_t2p_l5409_55367ab614_582 = value_582
                                                                                            _roots.scopes[-1].append(local_t2p_l5409_55367ab614_582)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_584 = local_t2p_l5409_55367ab614_582
                                                                                            value_585 = _Cell(value_584)
                                                                                            _stmt_stack[-1].append(value_585)
                                                                                            value_586 = "all"
                                                                                            value_587 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_586,))
                                                                                            _stmt_stack[-1].append(value_587)
                                                                                            value_588 = _Cell(value_587)
                                                                                            _stmt_stack[-1].append(value_588)
                                                                                            value_589 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_585, value_588)
                                                                                            _stmt_stack[-1].append(value_589)
                                                                                            local_t2p_l5410_1d8792f3ec_589 = value_589
                                                                                            _roots.scopes[-1].append(local_t2p_l5410_1d8792f3ec_589)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_591 = local_t2p_l5409_55367ab614_582
                                                                                            value_592 = _Cell(value_591)
                                                                                            _stmt_stack[-1].append(value_592)
                                                                                            value_593 = local_t2p_l5410_1d8792f3ec_589
                                                                                            value_594 = _Cell(value_593)
                                                                                            _stmt_stack[-1].append(value_594)
                                                                                            value_595 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_592, value_594)
                                                                                            _stmt_stack[-1].append(value_595)
                                                                                            local_t2p_l5411_1c5e6e9fb1_595 = value_595
                                                                                            _roots.scopes[-1].append(local_t2p_l5411_1c5e6e9fb1_595)
                                                                                        value_597 = local_t2p_l5411_1c5e6e9fb1_595
                                                                                        value_598 = _Cell(value_597)
                                                                                        _stmt_stack[-1].append(value_598)
                                                                                        value_599 = local_t2p_l5409_55367ab614_582
                                                                                        value_600 = _Cell(value_599)
                                                                                        _stmt_stack[-1].append(value_600)
                                                                                        value_601 = local_t2p_l5410_1d8792f3ec_589
                                                                                        value_602 = _Cell(value_601)
                                                                                        _stmt_stack[-1].append(value_602)
                                                                                        def value_603():
                                                                                            nonlocal local_t2p_l5373_f4e7180563_248
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    with _roots.heap.scope_context:
                                                                                                        with _roots.heap.statement_context:
                                                                                                            value_604 = local_t2p_l5385_538ccb5541_314.get()
                                                                                                            _stmt_stack[-1].append(value_604)
                                                                                                            value_605 = _Cell(value_604)
                                                                                                            _stmt_stack[-1].append(value_605)
                                                                                                            value_606 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_605)
                                                                                                            _stmt_stack[-1].append(value_606)
                                                                                                            value_607 = _Cell(value_606)
                                                                                                            _stmt_stack[-1].append(value_607)
                                                                                                            value_608 = local_t2p_l5386_5b32a9e919_318.get()
                                                                                                            _stmt_stack[-1].append(value_608)
                                                                                                            value_609 = _Cell(value_608)
                                                                                                            _stmt_stack[-1].append(value_609)
                                                                                                            value_610 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_609)
                                                                                                            _stmt_stack[-1].append(value_610)
                                                                                                            value_611 = _Cell(value_610)
                                                                                                            _stmt_stack[-1].append(value_611)
                                                                                                            value_612 = _roots.keep(_Vector([value_607, value_611], 2))
                                                                                                            local_t2p_l5412_f406791ecc_612 = _roots.bind(_Cell(value_612))
                                                                                                        value_614 = _roots.keep(local_t2p_l5412_f406791ecc_612)
                                                                                                        value_615 = value_614
                                                                                                    value_616 = _Cell(value_615)
                                                                                                    _stmt_stack[-1].append(value_616)
                                                                                                    value_617 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_616)
                                                                                                    _stmt_stack[-1].append(value_617)
                                                                                                    value_618 = _Cell(value_617)
                                                                                                    _stmt_stack[-1].append(value_618)
                                                                                                    value_619 = _roots.keep(_Vector([value_618], 1))
                                                                                                    local_t2p_l5413_f29440b91c_619 = _roots.bind(_Cell(value_619))
                                                                                                value_621 = _roots.keep(local_t2p_l5413_f29440b91c_619)
                                                                                                value_622 = value_621
                                                                                            return value_622
                                                                                        value_623 = _roots.keep(value_603())
                                                                                        value_624 = _Cell(value_623)
                                                                                        _stmt_stack[-1].append(value_624)
                                                                                        value_625 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_598, value_600, value_602, value_624)
                                                                                        _stmt_stack[-1].append(value_625)
                                                                                        value_626 = value_625
                                                                                    local_t2p_l5414_7ee618874e_626 = value_626
                                                                                    _roots.scopes[-1].append(local_t2p_l5414_7ee618874e_626)
                                                                                with _roots.heap.statement_context:
                                                                                    value_628 = local_t2p_l5414_7ee618874e_626
                                                                                    value_629 = _Cell(value_628)
                                                                                    _stmt_stack[-1].append(value_629)
                                                                                    value_630 = "then"
                                                                                    value_631 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_630,))
                                                                                    _stmt_stack[-1].append(value_631)
                                                                                    value_632 = _Cell(value_631)
                                                                                    _stmt_stack[-1].append(value_632)
                                                                                    value_633 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_629, value_632)
                                                                                    _stmt_stack[-1].append(value_633)
                                                                                    local_t2p_l5415_c8ce88658b_633 = value_633
                                                                                    _roots.scopes[-1].append(local_t2p_l5415_c8ce88658b_633)
                                                                                with _roots.heap.statement_context:
                                                                                    value_635 = local_t2p_l5414_7ee618874e_626
                                                                                    value_636 = _Cell(value_635)
                                                                                    _stmt_stack[-1].append(value_636)
                                                                                    value_637 = local_t2p_l5415_c8ce88658b_633
                                                                                    value_638 = _Cell(value_637)
                                                                                    _stmt_stack[-1].append(value_638)
                                                                                    value_639 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_636, value_638)
                                                                                    _stmt_stack[-1].append(value_639)
                                                                                    local_t2p_l5416_83e65c9caf_639 = value_639
                                                                                    _roots.scopes[-1].append(local_t2p_l5416_83e65c9caf_639)
                                                                                value_641 = local_t2p_l5416_83e65c9caf_639
                                                                                value_642 = _Cell(value_641)
                                                                                _stmt_stack[-1].append(value_642)
                                                                                value_643 = local_t2p_l5414_7ee618874e_626
                                                                                value_644 = _Cell(value_643)
                                                                                _stmt_stack[-1].append(value_644)
                                                                                value_645 = local_t2p_l5415_c8ce88658b_633
                                                                                value_646 = _Cell(value_645)
                                                                                _stmt_stack[-1].append(value_646)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_647 = _Cell("")
                                                                                        _stmt_stack[-1].append(value_647)
                                                                                        value_648 = _Cell(1.0)
                                                                                        _stmt_stack[-1].append(value_648)
                                                                                        value_649 = _Cell("([keyResult, valueResult]) => {\n                    handleMapResult(keyResult, valueResult, payload, key, input, inst, ctx);\n                }")
                                                                                        _stmt_stack[-1].append(value_649)
                                                                                        value_650 = _Cell(False)
                                                                                        _stmt_stack[-1].append(value_650)
                                                                                        value_651 = _Cell(True)
                                                                                        _stmt_stack[-1].append(value_651)
                                                                                        value_652 = local_t2p_l5344_f4246a6df0_0.get()
                                                                                        _stmt_stack[-1].append(value_652)
                                                                                        value_653 = _Cell(value_652)
                                                                                        _stmt_stack[-1].append(value_653)
                                                                                        value_654 = local_t2p_l5350_4a07e22c8c_6.get()
                                                                                        _stmt_stack[-1].append(value_654)
                                                                                        value_655 = _Cell(value_654)
                                                                                        _stmt_stack[-1].append(value_655)
                                                                                        value_656 = local_t2p_l5351_a676dfa5e4_7.get()
                                                                                        _stmt_stack[-1].append(value_656)
                                                                                        value_657 = _Cell(value_656)
                                                                                        _stmt_stack[-1].append(value_657)
                                                                                        value_658 = local_t2p_l5352_5ca7c58104_11.get()
                                                                                        _stmt_stack[-1].append(value_658)
                                                                                        value_659 = _Cell(value_658)
                                                                                        _stmt_stack[-1].append(value_659)
                                                                                        value_660 = local_t2p_l5379_88369b755d_284
                                                                                        value_661 = _Cell(value_660)
                                                                                        _stmt_stack[-1].append(value_661)
                                                                                        def value_662(capture0, capture1, capture2, capture3, capture4):
                                                                                            def invoke(argument5, argument6, argument7, argument8):
                                                                                                return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                                                                            def clone():
                                                                                                value_663 = capture0.get()
                                                                                                value_664 = _storage._copy_e18b50ad06c684(value_663, True)
                                                                                                value_665 = _Cell(value_664)
                                                                                                value_666 = capture1.get()
                                                                                                value_667 = _storage._copy_e18b50ad06c684(value_666, True)
                                                                                                value_668 = _Cell(value_667)
                                                                                                value_669 = capture2.get()
                                                                                                value_670 = _storage._copy_e18b50ad06c684(value_669, True)
                                                                                                value_671 = _Cell(value_670)
                                                                                                value_672 = capture3.get()
                                                                                                value_673 = _Cell(value_672)
                                                                                                value_674 = capture4.get()
                                                                                                value_675 = _storage._copy_e18b50ad06c684(value_674, True)
                                                                                                value_676 = _Cell(value_675)
                                                                                                return value_662(value_665, value_668, value_671, value_673, value_676)
                                                                                            return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958), (state, capture0, capture1, capture2, capture3, capture4,))
                                                                                        value_677 = _roots.keep(value_662(value_653, value_655, value_657, value_659, value_661))
                                                                                        value_678 = _Cell(value_677)
                                                                                        _stmt_stack[-1].append(value_678)
                                                                                        value_679 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_647, value_648, value_649, value_650, value_651, value_678)
                                                                                        _stmt_stack[-1].append(value_679)
                                                                                        value_680 = _Cell(value_679)
                                                                                        _stmt_stack[-1].append(value_680)
                                                                                        value_681 = _roots.keep(_Vector([value_680], 1))
                                                                                        local_t2p_l5417_d0c2e91e3d_681 = _roots.bind(_Cell(value_681))
                                                                                    value_683 = _roots.keep(local_t2p_l5417_d0c2e91e3d_681)
                                                                                    value_684 = value_683
                                                                                value_685 = _Cell(value_684)
                                                                                _stmt_stack[-1].append(value_685)
                                                                                value_686 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_642, value_644, value_646, value_685)
                                                                                _stmt_stack[-1].append(value_686)
                                                                                value_687 = value_686
                                                                            value_688 = _Cell(value_687)
                                                                            _stmt_stack[-1].append(value_688)
                                                                            value_689 = _roots.keep(_Vector([value_688], 1))
                                                                            local_t2p_l5418_fb59205d7d_689 = _roots.bind(_Cell(value_689))
                                                                        value_691 = _roots.keep(local_t2p_l5418_fb59205d7d_689)
                                                                        value_692 = value_691
                                                                    value_693 = _Cell(value_692)
                                                                    _stmt_stack[-1].append(value_693)
                                                                    value_694 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_575, value_577, value_579, value_693)
                                                                    _stmt_stack[-1].append(value_694)
                                                                    value_695 = value_694
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                value_696 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:77035")
                                                                _stmt_stack[-1].append(value_696)
                                                                value_697 = _Cell("handleMapResult")
                                                                _stmt_stack[-1].append(value_697)
                                                                value_698 = _Cell(7.0)
                                                                _stmt_stack[-1].append(value_698)
                                                                value_699 = _Cell("function handleMapResult(keyResult, valueResult, final, key, input, inst, ctx) {\n    if (keyResult.issues.length) {\n        if (util.propertyKeyTypes.has(typeof key)) {\n            final.issues.push(...util.prefixIssues(key, keyResult.issues));\n        }\n        else {\n            final.issues.push({\n                code: \"invalid_key\",\n                origin: \"map\",\n                input,\n                inst,\n                issues: keyResult.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())),\n            });\n        }\n    }\n    if (valueResult.issues.length) {\n        if (util.propertyKeyTypes.has(typeof key)) {\n            final.issues.push(...util.prefixIssues(key, valueResult.issues));\n        }\n        else {\n            final.issues.push({\n                origin: \"map\",\n                code: \"invalid_element\",\n                input,\n                inst,\n                key: key,\n                issues: valueResult.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config())),\n            });\n        }\n    }\n    final.value.set(keyResult.value, valueResult.value);\n}")
                                                                _stmt_stack[-1].append(value_699)
                                                                value_700 = _Cell(True)
                                                                _stmt_stack[-1].append(value_700)
                                                                value_701 = _Cell(True)
                                                                _stmt_stack[-1].append(value_701)
                                                                def value_702():
                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_769147494c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                    def clone():
                                                                        return value_702()
                                                                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_769147494c, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_769147494c), (state, ))
                                                                value_703 = _roots.keep(value_702())
                                                                value_704 = _Cell(value_703)
                                                                _stmt_stack[-1].append(value_704)
                                                                value_705 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_696, value_697, value_698, value_699, value_700, value_701, value_704)
                                                                _stmt_stack[-1].append(value_705)
                                                                value_706 = _Cell(value_705)
                                                                _stmt_stack[-1].append(value_706)
                                                                value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_707)
                                                                value_708 = _Cell(value_707)
                                                                _stmt_stack[-1].append(value_708)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_709 = local_t2p_l5385_538ccb5541_314.get()
                                                                        _stmt_stack[-1].append(value_709)
                                                                        value_710 = _Cell(value_709)
                                                                        _stmt_stack[-1].append(value_710)
                                                                        value_711 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_710)
                                                                        _stmt_stack[-1].append(value_711)
                                                                        value_712 = _Cell(value_711)
                                                                        _stmt_stack[-1].append(value_712)
                                                                        value_713 = local_t2p_l5386_5b32a9e919_318.get()
                                                                        _stmt_stack[-1].append(value_713)
                                                                        value_714 = _Cell(value_713)
                                                                        _stmt_stack[-1].append(value_714)
                                                                        value_715 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_714)
                                                                        _stmt_stack[-1].append(value_715)
                                                                        value_716 = _Cell(value_715)
                                                                        _stmt_stack[-1].append(value_716)
                                                                        value_717 = local_t2p_l5350_4a07e22c8c_6.get()
                                                                        _stmt_stack[-1].append(value_717)
                                                                        value_718 = _Cell(value_717)
                                                                        _stmt_stack[-1].append(value_718)
                                                                        value_719 = local_t2p_l5379_88369b755d_284
                                                                        value_720 = _Cell(value_719)
                                                                        _stmt_stack[-1].append(value_720)
                                                                        value_721 = local_t2p_l5352_5ca7c58104_11.get()
                                                                        _stmt_stack[-1].append(value_721)
                                                                        value_722 = _Cell(value_721)
                                                                        _stmt_stack[-1].append(value_722)
                                                                        value_723 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_722)
                                                                        _stmt_stack[-1].append(value_723)
                                                                        value_724 = _Cell(value_723)
                                                                        _stmt_stack[-1].append(value_724)
                                                                        value_725 = local_t2p_l5344_f4246a6df0_0.get()
                                                                        _stmt_stack[-1].append(value_725)
                                                                        value_726 = _Cell(value_725)
                                                                        _stmt_stack[-1].append(value_726)
                                                                        value_727 = local_t2p_l5351_a676dfa5e4_7.get()
                                                                        _stmt_stack[-1].append(value_727)
                                                                        value_728 = _Cell(value_727)
                                                                        _stmt_stack[-1].append(value_728)
                                                                        value_729 = _roots.keep(_Vector([value_712, value_716, value_718, value_720, value_724, value_726, value_728], 7))
                                                                        local_t2p_l5419_965eebd23f_729 = _roots.bind(_Cell(value_729))
                                                                    value_731 = _roots.keep(local_t2p_l5419_965eebd23f_729)
                                                                    value_732 = value_731
                                                                value_733 = _Cell(value_732)
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = _Cell("handleMapResult")
                                                                _stmt_stack[-1].append(value_734)
                                                                value_735 = _Cell(True)
                                                                _stmt_stack[-1].append(value_735)
                                                                value_736 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_706, value_708, value_733, value_734, value_735)
                                                                _stmt_stack[-1].append(value_736)
                                            value_255()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_737():
                                                nonlocal local_t2p_l5373_f4e7180563_248
                                                _stmt_stack.append([])
                                                try:
                                                    value_738 = local_t2p_l5372_3da81c91ac_243.get()
                                                    _stmt_stack[-1].append(value_738)
                                                    value_739 = _Cell(value_738)
                                                    _stmt_stack[-1].append(value_739)
                                                    value_740 = local_t2p_l5373_f4e7180563_248
                                                    value_741 = value_740 + 1.0
                                                    value_742 = _Cell(value_741)
                                                    _stmt_stack[-1].append(value_742)
                                                    value_743 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_739, value_742)
                                                    local_t2p_l5373_f4e7180563_248 = value_743
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_737()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_251:
                                if value_251.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l5420_ecc528cea7_743 = _roots.bind(_Cell(value_251.value))
                                        with _roots.heap.statement_context:
                                            value_745 = None
                                            try:
                                                try:
                                                    def value_747():
                                                        nonlocal local_t2p_l5373_f4e7180563_248
                                                        with _roots.heap.statement_context:
                                                            value_748 = local_t2p_l5372_3da81c91ac_243.get()
                                                            _stmt_stack[-1].append(value_748)
                                                            value_749 = _Cell(value_748)
                                                            _stmt_stack[-1].append(value_749)
                                                            value_750 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_749)
                                                    value_747()
                                                except _Thrown as value_746:
                                                    if value_746.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l5421_d6d282f92b_750 = _roots.bind(_Cell(value_746.value))
                                                    else:
                                                        raise
                                            except BaseException as value_746:
                                                value_745 = value_746
                                            if not isinstance(value_745, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_745):
                                                        pass
                                                except BaseException as value_746:
                                                    value_745 = value_746
                                            if value_745 is not None:
                                                raise value_745
                                        _stmt_stack.append([])
                                        try:
                                            value_752 = local_t2p_l5420_ecc528cea7_743.get()
                                            _stmt_stack[-1].append(value_752)
                                            raise _Thrown("_exception_e18b50ad06c684", value_752, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_251:
                            value_250 = value_251
                        if not isinstance(value_250, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_250):
                                    _stmt_stack.append([])
                                    try:
                                        value_753 = local_t2p_l5372_3da81c91ac_243.get()
                                        _stmt_stack[-1].append(value_753)
                                        value_754 = _Cell(value_753)
                                        _stmt_stack[-1].append(value_754)
                                        value_755 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_754)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_251:
                                value_250 = value_251
                        if value_250 is not None:
                            raise value_250
            _stmt_stack.append([])
            try:
                value_756 = local_t2p_l5353_d39918aefa_15.get()
                _stmt_stack[-1].append(value_756)
                value_757 = _Cell(value_756)
                _stmt_stack[-1].append(value_757)
                value_758 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_757)
                _stmt_stack[-1].append(value_758)
                value_759 = _Cell(value_758)
                _stmt_stack[-1].append(value_759)
                value_760 = _Cell("length")
                _stmt_stack[-1].append(value_760)
                value_761 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_759, value_760)
                _stmt_stack[-1].append(value_761)
                value_762 = _Cell(value_761)
                _stmt_stack[-1].append(value_762)
                value_763 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_762)
                if value_763:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_764 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_764)
                                        value_765 = _Cell(True)
                                        _stmt_stack[-1].append(value_765)
                                        value_766 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_764, value_765)
                                        _stmt_stack[-1].append(value_766)
                                        local_t2p_l5422_6a792670a6_766 = value_766
                                        _roots.scopes[-1].append(local_t2p_l5422_6a792670a6_766)
                                    with _roots.heap.statement_context:
                                        value_768 = local_t2p_l5422_6a792670a6_766
                                        value_769 = _Cell(value_768)
                                        _stmt_stack[-1].append(value_769)
                                        value_770 = "all"
                                        value_771 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_770,))
                                        _stmt_stack[-1].append(value_771)
                                        value_772 = _Cell(value_771)
                                        _stmt_stack[-1].append(value_772)
                                        value_773 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_769, value_772)
                                        _stmt_stack[-1].append(value_773)
                                        local_t2p_l5423_295cffd837_773 = value_773
                                        _roots.scopes[-1].append(local_t2p_l5423_295cffd837_773)
                                    with _roots.heap.statement_context:
                                        value_775 = local_t2p_l5422_6a792670a6_766
                                        value_776 = _Cell(value_775)
                                        _stmt_stack[-1].append(value_776)
                                        value_777 = local_t2p_l5423_295cffd837_773
                                        value_778 = _Cell(value_777)
                                        _stmt_stack[-1].append(value_778)
                                        value_779 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_776, value_778)
                                        _stmt_stack[-1].append(value_779)
                                        local_t2p_l5424_4413958419_779 = value_779
                                        _roots.scopes[-1].append(local_t2p_l5424_4413958419_779)
                                    value_781 = local_t2p_l5424_4413958419_779
                                    value_782 = _Cell(value_781)
                                    _stmt_stack[-1].append(value_782)
                                    value_783 = local_t2p_l5422_6a792670a6_766
                                    value_784 = _Cell(value_783)
                                    _stmt_stack[-1].append(value_784)
                                    value_785 = local_t2p_l5423_295cffd837_773
                                    value_786 = _Cell(value_785)
                                    _stmt_stack[-1].append(value_786)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_787 = local_t2p_l5353_d39918aefa_15.get()
                                            _stmt_stack[-1].append(value_787)
                                            value_788 = _Cell(value_787)
                                            _stmt_stack[-1].append(value_788)
                                            value_789 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_788)
                                            _stmt_stack[-1].append(value_789)
                                            value_790 = _Cell(value_789)
                                            _stmt_stack[-1].append(value_790)
                                            value_791 = _roots.keep(_Vector([value_790], 1))
                                            local_t2p_l5425_c733796764_791 = _roots.bind(_Cell(value_791))
                                        value_793 = _roots.keep(local_t2p_l5425_c733796764_791)
                                        value_794 = value_793
                                    value_795 = _Cell(value_794)
                                    _stmt_stack[-1].append(value_795)
                                    value_796 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_782, value_784, value_786, value_795)
                                    _stmt_stack[-1].append(value_796)
                                    value_797 = value_796
                                local_t2p_l5426_8d5e196352_797 = value_797
                                _roots.scopes[-1].append(local_t2p_l5426_8d5e196352_797)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_799 = local_t2p_l5426_8d5e196352_797
                                value_800 = _Cell(value_799)
                                _stmt_stack[-1].append(value_800)
                                value_801 = "then"
                                value_802 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_801,))
                                _stmt_stack[-1].append(value_802)
                                value_803 = _Cell(value_802)
                                _stmt_stack[-1].append(value_803)
                                value_804 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_800, value_803)
                                _stmt_stack[-1].append(value_804)
                                local_t2p_l5427_005c8ae944_804 = value_804
                                _roots.scopes[-1].append(local_t2p_l5427_005c8ae944_804)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_806 = local_t2p_l5426_8d5e196352_797
                                value_807 = _Cell(value_806)
                                _stmt_stack[-1].append(value_807)
                                value_808 = local_t2p_l5427_005c8ae944_804
                                value_809 = _Cell(value_808)
                                _stmt_stack[-1].append(value_809)
                                value_810 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_807, value_809)
                                _stmt_stack[-1].append(value_810)
                                local_t2p_l5428_837711f2ef_810 = value_810
                                _roots.scopes[-1].append(local_t2p_l5428_837711f2ef_810)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_812 = local_t2p_l5428_837711f2ef_810
                            value_813 = _Cell(value_812)
                            _stmt_stack[-1].append(value_813)
                            value_814 = local_t2p_l5426_8d5e196352_797
                            value_815 = _Cell(value_814)
                            _stmt_stack[-1].append(value_815)
                            value_816 = local_t2p_l5427_005c8ae944_804
                            value_817 = _Cell(value_816)
                            _stmt_stack[-1].append(value_817)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_818 = _Cell("")
                                    _stmt_stack[-1].append(value_818)
                                    value_819 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_819)
                                    value_820 = _Cell("() => payload")
                                    _stmt_stack[-1].append(value_820)
                                    value_821 = _Cell(False)
                                    _stmt_stack[-1].append(value_821)
                                    value_822 = _Cell(True)
                                    _stmt_stack[-1].append(value_822)
                                    value_823 = local_t2p_l5350_4a07e22c8c_6.get()
                                    _stmt_stack[-1].append(value_823)
                                    value_824 = _Cell(value_823)
                                    _stmt_stack[-1].append(value_824)
                                    def value_825(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_551de170a2(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_826 = capture0.get()
                                            value_827 = _storage._copy_e18b50ad06c684(value_826, True)
                                            value_828 = _Cell(value_827)
                                            return value_825(value_828)
                                        return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_551de170a2, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_551de170a2), (state, capture0,))
                                    value_829 = _roots.keep(value_825(value_824))
                                    value_830 = _Cell(value_829)
                                    _stmt_stack[-1].append(value_830)
                                    value_831 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_818, value_819, value_820, value_821, value_822, value_830)
                                    _stmt_stack[-1].append(value_831)
                                    value_832 = _Cell(value_831)
                                    _stmt_stack[-1].append(value_832)
                                    value_833 = _roots.keep(_Vector([value_832], 1))
                                    local_t2p_l5429_4dff7f8c22_833 = _roots.bind(_Cell(value_833))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_835 = _roots.keep(local_t2p_l5429_4dff7f8c22_833)
                                value_836 = value_835
                            value_837 = _Cell(value_836)
                            _stmt_stack[-1].append(value_837)
                            value_838 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_813, value_815, value_817, value_837)
                            _stmt_stack[-1].append(value_838)
                            value_839 = value_838
                        raise _Return(value_839)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_840 = local_t2p_l5350_4a07e22c8c_6.get()
                _stmt_stack[-1].append(value_840)
                raise _Return(value_840)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_841 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_841)
                raise _Return(value_841)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dbe80ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_e71dbe80ab(state, local_t2p_l5478_922787d4e6_0, local_t2p_l5479_257f2e1607_1, local_t2p_l5480_441c333f61_2, local_t2p_l5481_ceaba72030_3, local_t2p_l5482_c12267081a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e71dbe80ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dbe80ab, unit_05c5b9600a1d, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dbe80ab:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71dbe80ab = True
    with state._heap.frame(state, (local_t2p_l5478_922787d4e6_0, local_t2p_l5479_257f2e1607_1, local_t2p_l5480_441c333f61_2, local_t2p_l5481_ceaba72030_3, local_t2p_l5482_c12267081a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l5483_b3a53cb329_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l5483_b3a53cb329_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l5483_b3a53cb329_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "finalizeIssue"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l5484_fbace0aa83_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l5484_fbace0aa83_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l5483_b3a53cb329_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l5484_fbace0aa83_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l5485_d21fd49b2b_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l5485_d21fd49b2b_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l5485_d21fd49b2b_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l5483_b3a53cb329_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l5484_fbace0aa83_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l5482_c12267081a_4.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l5478_922787d4e6_0.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_33 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_34)
                                    _stmt_stack[-1].append(value_35)
                                    local_t2p_l5486_d08d7f9559_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l5486_d08d7f9559_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l5486_d08d7f9559_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = "config"
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l5487_8eeab87591_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l5487_8eeab87591_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l5486_d08d7f9559_35
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l5487_8eeab87591_42
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l5488_746228d046_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l5488_746228d046_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = local_t2p_l5488_746228d046_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l5486_d08d7f9559_35
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l5487_8eeab87591_42
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = _Vector([], 0)
                                        local_t2p_l5489_08d26029ab_56 = _roots.bind(_Cell(value_56))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_58 = _roots.keep(local_t2p_l5489_08d26029ab_56)
                                    value_59 = value_58
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = value_61
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _roots.keep(_Vector([value_30, value_32, value_63], 3))
                            local_t2p_l5490_1a08ccd408_64 = _roots.bind(_Cell(value_64))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = _roots.keep(local_t2p_l5490_1a08ccd408_64)
                        value_67 = value_66
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = value_69
                _roots.operands[0].append(value_70)
                return value_70
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cae28e6942 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cae28e6942(state, local_t2p_l5609_ea6ae5abbb_0, local_t2p_l5610_5272bb3c2c_1, local_t2p_l5611_49a5b0dda6_2, local_t2p_l5612_38795a7568_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cae28e6942"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cae28e6942, unit_15117e683c2d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cae28e6942:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cae28e6942 = True
    with state._heap.frame(state, (local_t2p_l5609_ea6ae5abbb_0, local_t2p_l5610_5272bb3c2c_1, local_t2p_l5611_49a5b0dda6_2, local_t2p_l5612_38795a7568_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5612_38795a7568_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5609_ea6ae5abbb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5610_5272bb3c2c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5612_38795a7568_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5612_38795a7568_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_f32a41d477(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f1e2e21d87 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f1e2e21d87(state, local_t2p_l5786_e24bf3fc0f_0, local_t2p_l5787_25b3bf8626_1, local_t2p_l5788_4718379eaf_2, local_t2p_l5789_a4be67c35b_3, local_t2p_l5790_b050f8a443_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f1e2e21d87"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1e2e21d87, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_571c9e1ba29a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1e2e21d87:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f1e2e21d87 = True
    with state._heap.frame(state, (local_t2p_l5786_e24bf3fc0f_0, local_t2p_l5787_25b3bf8626_1, local_t2p_l5788_4718379eaf_2, local_t2p_l5789_a4be67c35b_3, local_t2p_l5790_b050f8a443_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("values")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5791_91e8038690_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5791_91e8038690_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l5792_e57c78ea02_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l5792_e57c78ea02_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5792_e57c78ea02_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "init"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l5793_775e1b11de_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l5793_775e1b11de_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l5792_e57c78ea02_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l5793_775e1b11de_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l5794_405f697ccb_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l5794_405f697ccb_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l5794_405f697ccb_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l5792_e57c78ea02_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l5793_775e1b11de_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l5789_a4be67c35b_3.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l5790_b050f8a443_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l5795_479a5730b1_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l5795_479a5730b1_38)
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
                value_45 = local_t2p_l5791_91e8038690_8
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell("Set")
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(True)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_47, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_51 = local_t2p_l5790_b050f8a443_4.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell("values")
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = _roots.keep(_Vector([value_55], 1))
                        local_t2p_l5796_203a257432_56 = _roots.bind(_Cell(value_56))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_58 = _roots.keep(local_t2p_l5796_203a257432_56)
                    value_59 = value_58
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_50, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_62)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_64 = local_t2p_l5789_a4be67c35b_3.get()
                        _stmt_stack[-1].append(value_64)
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell("_zod")
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l5797_4b43d91084_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l5797_4b43d91084_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = "values"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                        local_t2p_l5798_a399be8f19_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l5798_a399be8f19_70)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_72 = local_t2p_l5791_91e8038690_8
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                            _stmt_stack[-1].append(value_74)
                            local_t2p_l5799_286e79ed33_74 = value_74
                            _roots.scopes[-1].append(local_t2p_l5799_286e79ed33_74)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_76 = local_t2p_l5797_4b43d91084_67
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l5798_a399be8f19_70
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l5799_286e79ed33_74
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
                        value_84 = local_t2p_l5799_286e79ed33_74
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_87 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l5800_466bbf199c_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l5800_466bbf199c_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l5800_466bbf199c_89
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = "defineLazyInternal"
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l5801_9524020f3f_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l5801_9524020f3f_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l5800_466bbf199c_89
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l5801_9524020f3f_96
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l5802_1f9decd73a_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l5802_1f9decd73a_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = local_t2p_l5802_1f9decd73a_102
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l5800_466bbf199c_89
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = local_t2p_l5801_9524020f3f_96
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = local_t2p_l5789_a4be67c35b_3.get()
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = "pattern"
                            value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell("")
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(1.0)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell("(zod) => {\n        const vals = zod.def.values;\n        // unmatchable fallback, RE2-safe: an empty alternation would compile to /^()$/, which matches \"\"\n        return new RegExp(vals.length\n            ? `^(${vals\n                .map((o) => typeof o === \"string\" ? util.escapeRegex(o) : o ? util.escapeRegex(o.toString()) : String(o))\n                .join(\"|\")})$`\n            : \"^[^\\\\s\\\\S]$\");\n    }")
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(False)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(True)
                            _stmt_stack[-1].append(value_119)
                            def value_120():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_120()
                                return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_8d2e3968bd), (state, ))
                            value_121 = _roots.keep(value_120())
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            value_123 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_115, value_116, value_117, value_118, value_119, value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _roots.keep(_Vector([value_111, value_114, value_124], 3))
                            local_t2p_l5803_eac7d35919_125 = _roots.bind(_Cell(value_125))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_127 = _roots.keep(local_t2p_l5803_eac7d35919_125)
                        value_128 = value_127
                    value_129 = _Cell(value_128)
                    _stmt_stack[-1].append(value_129)
                    value_130 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_129)
                    _stmt_stack[-1].append(value_130)
                    value_131 = value_130
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_132 = local_t2p_l5789_a4be67c35b_3.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("_zod")
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l5804_3857835c3d_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l5804_3857835c3d_135)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = "parse"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                        local_t2p_l5805_b9e554ca6b_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l5805_b9e554ca6b_138)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_140 = _Cell("")
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(2.0)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _Cell("(payload, _ctx) => {\n        const input = payload.value;\n        if (values.has(input)) {\n            return payload;\n        }\n        payload.issues.push({\n            code: \"invalid_value\",\n            values: def.values,\n            input,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(False)
                            _stmt_stack[-1].append(value_143)
                            value_144 = _Cell(True)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l5789_a4be67c35b_3.get()
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = local_t2p_l5790_b050f8a443_4.get()
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = local_t2p_l5791_91e8038690_8
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            def value_151(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_56496636fe(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_152 = capture0.get()
                                    value_153 = _storage._copy_e18b50ad06c684(value_152, True)
                                    value_154 = _Cell(value_153)
                                    value_155 = capture1.get()
                                    value_156 = _storage._copy_e18b50ad06c684(value_155, True)
                                    value_157 = _Cell(value_156)
                                    value_158 = capture2.get()
                                    value_159 = _Cell(value_158)
                                    return value_151(value_154, value_157, value_159)
                                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_56496636fe, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_56496636fe), (state, capture0, capture1, capture2,))
                            value_160 = _roots.keep(value_151(value_146, value_148, value_150))
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_140, value_141, value_142, value_143, value_144, value_161)
                            _stmt_stack[-1].append(value_162)
                            local_t2p_l5806_4e4567fe82_162 = value_162
                            _roots.scopes[-1].append(local_t2p_l5806_4e4567fe82_162)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_164 = local_t2p_l5804_3857835c3d_135
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = local_t2p_l5805_b9e554ca6b_138
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = local_t2p_l5806_4e4567fe82_162
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = _Cell(True)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_165, value_167, value_169, value_170)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_172 = local_t2p_l5806_4e4567fe82_162
                        value_173 = value_172
                    value_174 = _roots.keep(value_173)
            except (_Return, _Thrown) as _stmt_error:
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
                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_175)
                return value_175
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_84c38654c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_84c38654c2(state, local_t2p_l5889_32e5aa0c16_0, local_t2p_l5890_4488ead2d2_1, local_t2p_l5891_ba80340dc6_2, local_t2p_l5892_3056281db6_3, local_t2p_l5893_f80ed0bb0b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_84c38654c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_84c38654c2, unit_05c5b9600a1d, unit_3d8dc11f01f2, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_84c38654c2:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_84c38654c2 = True
    with state._heap.frame(state, (local_t2p_l5889_32e5aa0c16_0, local_t2p_l5890_4488ead2d2_1, local_t2p_l5891_ba80340dc6_2, local_t2p_l5892_3056281db6_3, local_t2p_l5893_f80ed0bb0b_4,)) as _roots:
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
                        local_t2p_l5894_38fc37a2e6_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l5894_38fc37a2e6_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l5894_38fc37a2e6_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l5895_ff2b9860dd_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l5895_ff2b9860dd_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l5894_38fc37a2e6_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l5895_ff2b9860dd_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l5896_eb1c1e77bd_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l5896_eb1c1e77bd_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l5896_eb1c1e77bd_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l5894_38fc37a2e6_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l5895_ff2b9860dd_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l5892_3056281db6_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l5893_f80ed0bb0b_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l5897_3bfe9d5c78_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l5897_3bfe9d5c78_34)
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
                        value_41 = local_t2p_l5892_3056281db6_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l5898_2ccffa6fc6_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l5898_2ccffa6fc6_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = "optin"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l5899_0412408fc4_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l5899_0412408fc4_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_49 = "optional"
                            value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                            local_t2p_l5900_d6143dad24_50 = value_50
                            _roots.scopes[-1].append(local_t2p_l5900_d6143dad24_50)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_52 = local_t2p_l5898_2ccffa6fc6_44
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l5899_0412408fc4_47
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l5900_d6143dad24_50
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
                        value_60 = local_t2p_l5900_d6143dad24_50
                        value_61 = value_60
                    value_62 = _roots.keep(value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_63 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("globalConfig")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = _Cell("memoizer")
                        _stmt_stack[-1].append(value_70)
                        value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                        _stmt_stack[-1].append(value_71)
                        local_t2p_l5901_32269b25e1_71 = value_71
                        _roots.scopes[-1].append(local_t2p_l5901_32269b25e1_71)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_73 = local_t2p_l5901_32269b25e1_71
                    value_74 = value_73.tag
                    value_75 = value_74 == 0
                    value_76 = value_75
                    if not value_75:
                        value_77 = local_t2p_l5901_32269b25e1_71
                        value_78 = value_77.tag
                        value_79 = value_78 == 1
                        value_76 = value_79
                    if value_76:
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_81)
                        value_80 = value_81
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_82 = local_t2p_l5901_32269b25e1_71
                                local_t2p_l5902_797153a108_82 = value_82
                                _roots.scopes[-1].append(local_t2p_l5902_797153a108_82)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_84 = local_t2p_l5902_797153a108_82
                                value_85 = _Cell(value_84)
                                _stmt_stack[-1].append(value_85)
                                value_86 = "guard"
                                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_85, value_88)
                                _stmt_stack[-1].append(value_89)
                                local_t2p_l5903_510894c5d4_89 = value_89
                                _roots.scopes[-1].append(local_t2p_l5903_510894c5d4_89)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_91 = local_t2p_l5902_797153a108_82
                                value_92 = _Cell(value_91)
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l5903_510894c5d4_89
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_92, value_94)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l5904_089dcb574a_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l5904_089dcb574a_95)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_97 = local_t2p_l5904_089dcb574a_95
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l5902_797153a108_82
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l5903_510894c5d4_89
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            with _roots.heap.scope_context:
                                try:
                                    value_103 = local_t2p_l5892_3056281db6_3.get()
                                    value_104 = _Cell(value_103)
                                    value_105 = _Vector([value_104], 1)
                                    local_t2p_l5905_fbb4c8c3cf_105 = _roots.bind(_Cell(value_105))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_107 = _roots.keep(local_t2p_l5905_fbb4c8c3cf_105)
                                value_108 = value_107
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_98, value_100, value_102, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = value_110
                        value_80 = value_111
                    value_112 = _roots.keep(value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_113 = local_t2p_l5892_3056281db6_3.get()
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell("_zod")
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_114, value_115)
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l5906_7367b76b3d_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l5906_7367b76b3d_116)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_118 = "parse"
                        value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                        local_t2p_l5907_cb42007970_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l5907_cb42007970_119)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_121 = _Cell("")
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(2.0)
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell("(payload, ctx) => {\n        if (ctx.direction === \"backward\") {\n            throw new core.$ZodEncodeError(inst.constructor.name);\n        }\n        const _out = def.transform(payload.value, payload);\n        if (ctx.async) {\n            const output = _out instanceof Promise ? _out : Promise.resolve(_out);\n            return output.then((output) => {\n                payload.value = output;\n                return payload;\n            });\n        }\n        if (_out instanceof Promise) {\n            throw new core.$ZodAsyncError();\n        }\n        payload.value = _out;\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(False)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(True)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l5892_3056281db6_3.get()
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l5893_f80ed0bb0b_4.get()
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            def value_130(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_42b213b149(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_131 = capture0.get()
                                    value_132 = _storage._copy_e18b50ad06c684(value_131, True)
                                    value_133 = _Cell(value_132)
                                    value_134 = capture1.get()
                                    value_135 = _storage._copy_e18b50ad06c684(value_134, True)
                                    value_136 = _Cell(value_135)
                                    return value_130(value_133, value_136)
                                return _Function(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_42b213b149, invoke, clone, state._function_code(unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_42b213b149), (state, capture0, capture1,))
                            value_137 = _roots.keep(value_130(value_127, value_129))
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_121, value_122, value_123, value_124, value_125, value_138)
                            _stmt_stack[-1].append(value_139)
                            local_t2p_l5908_b4f55f0cb3_139 = value_139
                            _roots.scopes[-1].append(local_t2p_l5908_b4f55f0cb3_139)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_141 = local_t2p_l5906_7367b76b3d_116
                            value_142 = _Cell(value_141)
                            _stmt_stack[-1].append(value_142)
                            value_143 = local_t2p_l5907_cb42007970_119
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = local_t2p_l5908_b4f55f0cb3_139
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(True)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_142, value_144, value_146, value_147)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_149 = local_t2p_l5908_b4f55f0cb3_139
                        value_150 = value_149
                    value_151 = _roots.keep(value_150)
            except (_Return, _Thrown) as _stmt_error:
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
                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_152)
                return value_152
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27a1dac6cd = False
def fn____npm_cache_packages_e149b34141797f1bdf_27a1dac6cd(state, local_t2p_l5909_e185e422af_0, local_t2p_l5910_ec468dd215_1, local_t2p_l5911_98d63a2d5f_2, local_t2p_l5912_944805674e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27a1dac6cd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a1dac6cd, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a1dac6cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a1dac6cd = True
    with state._heap.frame(state, (local_t2p_l5909_e185e422af_0, local_t2p_l5910_ec468dd215_1, local_t2p_l5911_98d63a2d5f_2, local_t2p_l5912_944805674e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5912_944805674e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5909_e185e422af_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5910_ec468dd215_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5912_944805674e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5912_944805674e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_84c38654c2(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_232be39c13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_232be39c13(state, local_t2p_l6100_4ba4fe029d_0, local_t2p_l6101_7473927bed_1, local_t2p_l6102_1af089d6f2_2, local_t2p_l6103_7350777619_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_232be39c13"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_232be39c13, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_232be39c13:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_232be39c13 = True
    with state._heap.frame(state, (local_t2p_l6100_4ba4fe029d_0, local_t2p_l6101_7473927bed_1, local_t2p_l6102_1af089d6f2_2, local_t2p_l6103_7350777619_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6103_7350777619_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6100_4ba4fe029d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6101_7473927bed_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6103_7350777619_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_5f8e1834c3(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_603119b2c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_603119b2c2(state, local_t2p_l6239_325ec038f4_0, local_t2p_l6240_f95bc8cd60_1, local_t2p_l6241_93a3db1c0e_2, local_t2p_l6242_0f3e9f2cd1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_603119b2c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_603119b2c2, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_603119b2c2:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_603119b2c2 = True
    with state._heap.frame(state, (local_t2p_l6239_325ec038f4_0, local_t2p_l6240_f95bc8cd60_1, local_t2p_l6241_93a3db1c0e_2, local_t2p_l6242_0f3e9f2cd1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6242_0f3e9f2cd1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6239_325ec038f4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6240_f95bc8cd60_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6242_0f3e9f2cd1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_fd8bb2fab2(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dea62a186a = False
def fn____npm_cache_packages_e149b34141797f1bdf_dea62a186a(state, local_t2p_l6284_854b227eef_0, local_t2p_l6285_d94e8ba894_1, local_t2p_l6286_51ba1f6bdd_2, local_t2p_l6287_d438ed0ec5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dea62a186a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dea62a186a, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dea62a186a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dea62a186a = True
    with state._heap.frame(state, (local_t2p_l6284_854b227eef_0, local_t2p_l6285_d94e8ba894_1, local_t2p_l6286_51ba1f6bdd_2, local_t2p_l6287_d438ed0ec5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6287_d438ed0ec5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6284_854b227eef_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6285_d94e8ba894_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6287_d438ed0ec5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6287_d438ed0ec5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_41aec88192(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7a43a6540b = False
def fn____npm_cache_packages_e149b34141797f1bdf_7a43a6540b(state, local_t2p_l6326_61a9cadf74_0, local_t2p_l6327_f015cfef1e_1, local_t2p_l6328_6bbd4f0dfb_2, local_t2p_l6329_1bdaed7e24_3, local_t2p_l6330_2f8fb7c533_4, local_t2p_l6331_8055126377_5, local_t2p_l6332_7f7f982c21_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7a43a6540b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a43a6540b, unit_232313f05355, unit_31bab27ef392, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a43a6540b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7a43a6540b = True
    with state._heap.frame(state, (local_t2p_l6326_61a9cadf74_0, local_t2p_l6327_f015cfef1e_1, local_t2p_l6328_6bbd4f0dfb_2, local_t2p_l6329_1bdaed7e24_3, local_t2p_l6330_2f8fb7c533_4, local_t2p_l6331_8055126377_5, local_t2p_l6332_7f7f982c21_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("result")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l6333_ef2f1e4389_10 = value_10
                _roots.scopes[-1].append(local_t2p_l6333_ef2f1e4389_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l6333_ef2f1e4389_10
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l6327_f015cfef1e_1.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("innerType")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("_zod")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l6334_a3a5dbbf63_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l6334_a3a5dbbf63_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l6334_a3a5dbbf63_20
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = "run"
                        value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l6335_324d225c10_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l6335_324d225c10_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l6334_a3a5dbbf63_20
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = local_t2p_l6335_324d225c10_27
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                        _stmt_stack[-1].append(value_33)
                        local_t2p_l6336_6c32866c1f_33 = value_33
                        _roots.scopes[-1].append(local_t2p_l6336_6c32866c1f_33)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_35 = local_t2p_l6336_6c32866c1f_33
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = local_t2p_l6334_a3a5dbbf63_20
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l6335_324d225c10_27
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    with _roots.heap.scope_context:
                        try:
                            value_41 = local_t2p_l6331_8055126377_5.get()
                            value_42 = _Cell(value_41)
                            value_43 = local_t2p_l6332_7f7f982c21_6.get()
                            value_44 = _Cell(value_43)
                            value_45 = _Vector([value_42, value_44], 2)
                            local_t2p_l6337_9ec677d221_45 = _roots.bind(_Cell(value_45))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l6337_9ec677d221_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l6333_ef2f1e4389_10
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("Promise")
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(True)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_57, value_61)
                value_63 = value_62
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_65)
                if value_66:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_67 = local_t2p_l6333_ef2f1e4389_10
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                                _stmt_stack[-1].append(value_69)
                                local_t2p_l6338_53c84a18b4_69 = value_69
                                _roots.scopes[-1].append(local_t2p_l6338_53c84a18b4_69)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_71 = local_t2p_l6338_53c84a18b4_69
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = "then"
                                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_72, value_75)
                                _stmt_stack[-1].append(value_76)
                                local_t2p_l6339_26075af7e5_76 = value_76
                                _roots.scopes[-1].append(local_t2p_l6339_26075af7e5_76)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_78 = local_t2p_l6338_53c84a18b4_69
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l6339_26075af7e5_76
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_79, value_81)
                                _stmt_stack[-1].append(value_82)
                                local_t2p_l6340_524ca78b70_82 = value_82
                                _roots.scopes[-1].append(local_t2p_l6340_524ca78b70_82)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_84 = local_t2p_l6340_524ca78b70_82
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l6338_53c84a18b4_69
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l6339_26075af7e5_76
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_90 = _Cell("")
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("(result) => handleNonOptionalResult(result, inst)")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(False)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(True)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = local_t2p_l6326_61a9cadf74_0.get()
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    def value_97(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_98 = capture0.get()
                                            value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                                            value_100 = _Cell(value_99)
                                            return value_97(value_100)
                                        return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_9b62b5f27e), (state, capture0,))
                                    value_101 = _roots.keep(value_97(value_96))
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_90, value_91, value_92, value_93, value_94, value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _roots.keep(_Vector([value_104], 1))
                                    local_t2p_l6341_d605abdca1_105 = _roots.bind(_Cell(value_105))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_107 = _roots.keep(local_t2p_l6341_d605abdca1_105)
                                value_108 = value_107
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_85, value_87, value_89, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = value_110
                        _roots.operands[0].append(value_111)
                        return value_111
                    except (_Return, _Thrown) as _stmt_error:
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
                value_112 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:89410")
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell("handleNonOptionalResult")
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(2.0)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("function handleNonOptionalResult(payload, inst) {\n    if (!payload.issues.length && payload.value === undefined) {\n        payload.issues.push({\n            code: \"invalid_type\",\n            expected: \"nonoptional\",\n            input: payload.value,\n            inst,\n        });\n    }\n    return payload;\n}")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(True)
                _stmt_stack[-1].append(value_117)
                def value_118():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_27ef8d809b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_118()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_27ef8d809b, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_27ef8d809b), (state, ))
                value_119 = _roots.keep(value_118())
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_112, value_113, value_114, value_115, value_116, value_117, value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l6333_ef2f1e4389_10
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = local_t2p_l6326_61a9cadf74_0.get()
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = _roots.keep(_Vector([value_128, value_130], 2))
                        local_t2p_l6342_cb7b3a66cc_131 = _roots.bind(_Cell(value_131))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_133 = _roots.keep(local_t2p_l6342_cb7b3a66cc_131)
                    value_134 = value_133
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell("handleNonOptionalResult")
                _stmt_stack[-1].append(value_136)
                value_137 = _Cell(True)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_122, value_124, value_135, value_136, value_137)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b376c12603 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b376c12603(state, local_t2p_l6435_4a59cee6d6_0, local_t2p_l6436_b10280135a_1, local_t2p_l6437_dcacb62039_2, local_t2p_l6438_ae5e69fe87_3, local_t2p_l6439_8b692fd407_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b376c12603"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b376c12603, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b376c12603:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b376c12603 = True
    with state._heap.frame(state, (local_t2p_l6435_4a59cee6d6_0, local_t2p_l6436_b10280135a_1, local_t2p_l6437_dcacb62039_2, local_t2p_l6438_ae5e69fe87_3, local_t2p_l6439_8b692fd407_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l6435_4a59cee6d6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l6439_8b692fd407_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l6436_b10280135a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l6437_dcacb62039_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l6439_8b692fd407_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_398eeb7ebc(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38d0288fb3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_38d0288fb3(state, local_t2p_l6591_739bb4fd24_0, local_t2p_l6592_29aec3d64d_1, local_t2p_l6593_c67825b18c_2, local_t2p_l6594_027d0df1e8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38d0288fb3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38d0288fb3, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38d0288fb3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38d0288fb3 = True
    with state._heap.frame(state, (local_t2p_l6591_739bb4fd24_0, local_t2p_l6592_29aec3d64d_1, local_t2p_l6593_c67825b18c_2, local_t2p_l6594_027d0df1e8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6594_027d0df1e8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("out")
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
                value_16 = _Cell("optout")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2954525fd6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2954525fd6(state, local_t2p_l6744_c3f0eb4586_0, local_t2p_l6745_cbaf797fd2_1, local_t2p_l6746_6b84bc6a2c_2, local_t2p_l6747_e852400081_3, local_t2p_l6748_0351210bed_4, local_t2p_l6749_b253dce07e_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2954525fd6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2954525fd6, unit_232313f05355, unit_31bab27ef392, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2954525fd6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2954525fd6 = True
    with state._heap.frame(state, (local_t2p_l6744_c3f0eb4586_0, local_t2p_l6745_cbaf797fd2_1, local_t2p_l6746_6b84bc6a2c_2, local_t2p_l6747_e852400081_3, local_t2p_l6748_0351210bed_4, local_t2p_l6749_b253dce07e_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:95374")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("handleCodecAResult")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(3.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function handleCodecAResult(result, def, ctx) {\n    if (result.issues.length) {\n        // prevent further checks\n        result.aborted = true;\n        return result;\n    }\n    const direction = ctx.direction || \"forward\";\n    if (direction === \"forward\") {\n        const transformed = def.transform(result.value, result);\n        if (transformed instanceof Promise) {\n            return transformed.then((value) => handleCodecTxResult(result, value, def.out, ctx));\n        }\n        return handleCodecTxResult(result, transformed, def.out, ctx);\n    }\n    else {\n        const transformed = def.reverseTransform(result.value, result);\n        if (transformed instanceof Promise) {\n            return transformed.then((value) => handleCodecTxResult(result, value, def.in, ctx));\n        }\n        return handleCodecTxResult(result, transformed, def.in, ctx);\n    }\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_6b50c5482b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_6b50c5482b, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_6b50c5482b), (state, ))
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
                    try:
                        value_20 = local_t2p_l6749_b253dce07e_5.get()
                        value_21 = _Cell(value_20)
                        value_22 = local_t2p_l6744_c3f0eb4586_0.get()
                        value_23 = _Cell(value_22)
                        value_24 = local_t2p_l6745_cbaf797fd2_1.get()
                        value_25 = _Cell(value_24)
                        value_26 = _Vector([value_21, value_23, value_25], 3)
                        local_t2p_l6750_6bb96d2c2e_26 = _roots.bind(_Cell(value_26))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = _roots.keep(local_t2p_l6750_6bb96d2c2e_26)
                    value_29 = value_28
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell("handleCodecAResult")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(True)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_30, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                _roots.operands[0].append(value_33)
                return value_33
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3(state, local_t2p_l7137_e72ec5f4c4_0, local_t2p_l7138_8732e0b34f_1, local_t2p_l7139_9dede0aacb_2, local_t2p_l7140_3d31041614_3, local_t2p_l7141_c1e15c783c_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_296d5162c3 = True
    with state._heap.frame(state, (local_t2p_l7137_e72ec5f4c4_0, local_t2p_l7138_8732e0b34f_1, local_t2p_l7139_9dede0aacb_2, local_t2p_l7140_3d31041614_3, local_t2p_l7141_c1e15c783c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l7137_e72ec5f4c4_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l7141_c1e15c783c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7138_8732e0b34f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7139_9dede0aacb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7141_c1e15c783c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_fd605de26a(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e = False
def fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e(state, local_t2p_l7208_b426a7e4bc_0, local_t2p_l7209_2ccda53f1d_1, local_t2p_l7210_3ff118c529_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e, unit_a28d0c353178, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3eb4e0653e = True
    with state._heap.frame(state, (local_t2p_l7208_b426a7e4bc_0, local_t2p_l7209_2ccda53f1d_1, local_t2p_l7210_3ff118c529_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7210_3ff118c529_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7210_3ff118c529_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("@t2:async:102999:103006:parameterInput")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_10)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l7210_3ff118c529_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l7208_b426a7e4bc_0.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l7209_2ccda53f1d_1.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                def value_18(capture0, capture1):
                    def invoke(argument2):
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_19 = capture0.get()
                        value_20 = _storage._copy_e18b50ad06c684(value_19, True)
                        value_21 = _Cell(value_20)
                        value_22 = capture1.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        return value_18(value_21, value_24)
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7a21c07eda), (state, capture0, capture1,))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d4b5dbe384 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d4b5dbe384(state, local_t2p_l7436_c0c084a89a_0, local_t2p_l7437_53a91c2140_1, local_t2p_l7438_962a315365_2, local_t2p_l7439_717dee6ee4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d4b5dbe384"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4b5dbe384, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4b5dbe384:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d4b5dbe384 = True
    with state._heap.frame(state, (local_t2p_l7436_c0c084a89a_0, local_t2p_l7437_53a91c2140_1, local_t2p_l7438_962a315365_2, local_t2p_l7439_717dee6ee4_3,)) as _roots:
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
                                value_5 = local_t2p_l7439_717dee6ee4_3.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell("innerType")
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                                _stmt_stack[-1].append(value_8)
                                local_t2p_l7440_12424e91b4_8 = value_8
                                _roots.scopes[-1].append(local_t2p_l7440_12424e91b4_8)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = local_t2p_l7440_12424e91b4_8
                            value_11 = value_10.tag
                            value_12 = value_11 == 0
                            value_13 = value_12
                            if not value_12:
                                value_14 = local_t2p_l7440_12424e91b4_8
                                value_15 = value_14.tag
                                value_16 = value_15 == 1
                                value_13 = value_16
                            if value_13:
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_18)
                                value_17 = value_18
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_19 = local_t2p_l7440_12424e91b4_8
                                        value_20 = _Cell(value_19)
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell("_zod")
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l7441_cca4d57103_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l7441_cca4d57103_22)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_24 = local_t2p_l7441_cca4d57103_22
                                    value_25 = value_24.tag
                                    value_26 = value_25 == 0
                                    value_27 = value_26
                                    if not value_26:
                                        value_28 = local_t2p_l7441_cca4d57103_22
                                        value_29 = value_28.tag
                                        value_30 = value_29 == 1
                                        value_27 = value_30
                                    if value_27:
                                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_32)
                                        value_31 = value_32
                                    else:
                                        value_33 = local_t2p_l7441_cca4d57103_22
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell("optout")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_31 = value_36
                                    value_37 = _roots.keep(value_31)
                                value_17 = value_37
                            value_38 = _roots.keep(value_17)
                        local_t2p_l7442_fcea71593c_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l7442_fcea71593c_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l7442_fcea71593c_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l7442_fcea71593c_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = _Cell("undefined")
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(True)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_47 = value_50
                    else:
                        value_51 = local_t2p_l7442_fcea71593c_38
                        value_47 = value_51
                    value_52 = _roots.keep(value_47)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_917b825d96 = False
def fn____npm_cache_packages_e149b34141797f1bdf_917b825d96(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_917b825d96"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_917b825d96, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_917b825d96:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_917b825d96 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_94fb29d873.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5a3727a5c4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_1d091c6d4d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_66d292779b = False
def fn____npm_cache_packages_e149b34141797f1bdf_66d292779b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_66d292779b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_66d292779b, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_66d292779b:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_66d292779b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_03a499471e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc = False
def fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cf4815cbc = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_fcf227acce.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5664ce4ba2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_382381d7cb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d = False
def fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2796ea6c5d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_d94f7c657c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e7da41706 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_32fd63052e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b = False
def fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_073b254d2b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3b31035ff4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b182083da3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b182083da3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b182083da3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b182083da3, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b182083da3:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b182083da3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_e0d881848b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b = False
def fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b63aebab8b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7d199f4ce1.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07 = False
def fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_45f1021f07 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3648fd06f9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9dd1fe2759 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9dd1fe2759(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9dd1fe2759"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dd1fe2759, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dd1fe2759:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9dd1fe2759 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodURL")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4c4729b81 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4c4729b81(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4c4729b81"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4c4729b81, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4c4729b81:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4c4729b81 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodISODate")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ced162c834 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ced162c834(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ced162c834"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ced162c834, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ced162c834:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ced162c834 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodObject")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bfde14b492 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bfde14b492(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bfde14b492"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfde14b492, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfde14b492:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bfde14b492 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodTuple")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0db507cf3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0db507cf3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0db507cf3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0db507cf3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0db507cf3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0db507cf3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodLazy")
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
