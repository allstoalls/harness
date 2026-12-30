# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_5576c0df9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_5576c0df9a(state, local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5576c0df9a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5576c0df9a, unit_232313f05355, unit_4d89f1d7a209, unit_58f9b655bc45, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5576c0df9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5576c0df9a = True
    with state._heap.frame(state, (local_t2p_l155_a896252f35_0, local_t2p_l156_cfe87aebb9_1, local_t2p_l157_50fb04dc1b_2, local_t2p_l158_d72a5b5a82_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("length")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l159_6525af1b89_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("bit")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l160_dba3228c45_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("sum")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l161_56399994a4_15 = _roots.bind(_Cell(value_15))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l159_6525af1b89_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l158_d72a5b5a82_3.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("length")
                _stmt_stack[-1].append(value_21)
                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l160_dba3228c45_11.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = 1.0
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_27,))
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_26, value_29)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l161_56399994a4_15.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = 0.0
                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_33,))
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_35)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_37 = local_t2p_l159_6525af1b89_7.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                        value_42 = value_41
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_42:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_43 = _Cell("value")
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(False)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_43, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l162_8080691cd2_45 = _roots.bind(_Cell(value_45))
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_47 = local_t2p_l162_8080691cd2_45.get()
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                with _roots.heap.scope_context:
                                    try:
                                        value_49 = local_t2p_l158_d72a5b5a82_3.get()
                                        local_t2p_l163_2b47db7f96_49 = value_49
                                        _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_49)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_51 = local_t2p_l163_2b47db7f96_49
                                        value_52 = _Cell(value_51)
                                        _stmt_stack[-1].append(value_52)
                                        value_53 = "charCodeAt"
                                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                        _stmt_stack[-1].append(value_54)
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        local_t2p_l164_eedf7b2887_56 = value_56
                                        _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_56)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_58 = local_t2p_l163_2b47db7f96_49
                                        value_59 = _Cell(value_58)
                                        _stmt_stack[-1].append(value_59)
                                        value_60 = local_t2p_l164_eedf7b2887_56
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                        _stmt_stack[-1].append(value_62)
                                        local_t2p_l165_e9f40e69ab_62 = value_62
                                        _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_62)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_64 = local_t2p_l165_e9f40e69ab_62
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = local_t2p_l163_2b47db7f96_49
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l164_eedf7b2887_56
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_70():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_71 = local_t2p_l159_6525af1b89_7.get()
                                                        _stmt_stack[-1].append(value_71)
                                                        value_72 = _Cell(value_71)
                                                        _stmt_stack[-1].append(value_72)
                                                        value_73 = _Cell("length")
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_72, value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        local_t2p_l166_17780fbaaa_76 = value_76
                                                        _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_76)
                                                    with _roots.heap.statement_context:
                                                        value_78 = local_t2p_l166_17780fbaaa_76
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(-1.0)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_79, value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        local_t2p_l167_539316a31d_81 = value_81
                                                        _roots.scopes[-1].append(local_t2p_l167_539316a31d_81)
                                                    with _roots.heap.statement_context:
                                                        value_83 = local_t2p_l159_6525af1b89_7.get()
                                                        _stmt_stack[-1].append(value_83)
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = local_t2p_l167_539316a31d_81
                                                        value_86 = _Cell(value_85)
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_84, value_86)
                                                    value_88 = local_t2p_l167_539316a31d_81
                                                    value_89 = value_88
                                                return value_89
                                            value_90 = _roots.keep(value_70())
                                            value_91 = _Cell(value_90)
                                            _stmt_stack[-1].append(value_91)
                                            value_92 = _roots.keep(_Vector([value_91], 1))
                                            local_t2p_l168_b0cb593167_92 = _roots.bind(_Cell(value_92))
                                        value_94 = _roots.keep(local_t2p_l168_b0cb593167_92)
                                        value_95 = value_94
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = value_97
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = 48.0
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_100,))
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_99, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_104)
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_106 = local_t2p_l160_dba3228c45_11.get()
                                            _stmt_stack[-1].append(value_106)
                                            value_107 = _Cell(value_106)
                                            _stmt_stack[-1].append(value_107)
                                            value_108 = _Cell("bit")
                                            _stmt_stack[-1].append(value_108)
                                            value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_107, value_108)
                                            _stmt_stack[-1].append(value_109)
                                            local_t2p_l169_cfb1510321_109 = _roots.bind(_Cell(value_109))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_111():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_112 = local_t2p_l169_cfb1510321_109.get()
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = 1.0
                                                    value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_114,))
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitXor_2066____22a3715bd6(state, value_113, value_116)
                                                    _stmt_stack[-1].append(value_117)
                                                    local_t2p_l170_ee05324780_117 = value_117
                                                    _roots.scopes[-1].append(local_t2p_l170_ee05324780_117)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_119 = local_t2p_l160_dba3228c45_11.get()
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = _Cell(value_119)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = local_t2p_l170_ee05324780_117
                                                    value_122 = _Cell(value_121)
                                                    _stmt_stack[-1].append(value_122)
                                                    value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_120, value_122)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_124 = local_t2p_l170_ee05324780_117
                                                value_125 = value_124
                                            return value_125
                                        value_126 = _roots.keep(value_111())
                                        value_127 = value_126
                                    value_128 = _roots.keep(value_127)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_129 = local_t2p_l161_56399994a4_15.get()
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = _Cell(value_129)
                                            _stmt_stack[-1].append(value_130)
                                            value_131 = _Cell("sum")
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_130, value_131)
                                            _stmt_stack[-1].append(value_132)
                                            local_t2p_l171_a234491217_132 = _roots.bind(_Cell(value_132))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_134():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_135 = local_t2p_l171_a234491217_132.get()
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = local_t2p_l160_dba3228c45_11.get()
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = _Cell(value_137)
                                                    _stmt_stack[-1].append(value_138)
                                                    value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_140)
                                                    if value_141:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_143 = 0.0
                                                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_143,))
                                                                value_145 = _Cell(value_144)
                                                                value_146 = 2.0
                                                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_146,))
                                                                value_148 = _Cell(value_147)
                                                                value_149 = 4.0
                                                                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_149,))
                                                                value_151 = _Cell(value_150)
                                                                value_152 = 6.0
                                                                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_152,))
                                                                value_154 = _Cell(value_153)
                                                                value_155 = 8.0
                                                                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
                                                                value_157 = _Cell(value_156)
                                                                value_158 = 1.0
                                                                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_158,))
                                                                value_160 = _Cell(value_159)
                                                                value_161 = 3.0
                                                                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_161,))
                                                                value_163 = _Cell(value_162)
                                                                value_164 = 5.0
                                                                value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_164,))
                                                                value_166 = _Cell(value_165)
                                                                value_167 = 7.0
                                                                value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_167,))
                                                                value_169 = _Cell(value_168)
                                                                value_170 = 9.0
                                                                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_170,))
                                                                value_172 = _Cell(value_171)
                                                                value_173 = _Vector([value_145, value_148, value_151, value_154, value_157, value_160, value_163, value_166, value_169, value_172], 10)
                                                                local_t2p_l172_329f1406cf_173 = _roots.bind(_Cell(value_173))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_175 = _roots.keep(local_t2p_l172_329f1406cf_173)
                                                            value_176 = value_175
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = local_t2p_l162_8080691cd2_45.get()
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_179, value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_142 = value_184
                                                    else:
                                                        value_185 = local_t2p_l162_8080691cd2_45.get()
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        value_142 = value_187
                                                    value_188 = _Cell(value_142)
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_136, value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    local_t2p_l173_06567c6827_189 = value_189
                                                    _roots.scopes[-1].append(local_t2p_l173_06567c6827_189)
                                                _stmt_stack.append([])
                                                try:
                                                    value_191 = local_t2p_l161_56399994a4_15.get()
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = _Cell(value_191)
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = local_t2p_l173_06567c6827_189
                                                    value_194 = _Cell(value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_192, value_194)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_196 = local_t2p_l173_06567c6827_189
                                                value_197 = value_196
                                            return value_197
                                        value_198 = _roots.keep(value_134())
                                        value_199 = value_198
                                    value_200 = _roots.keep(value_199)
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
                value_201 = local_t2p_l161_56399994a4_15.get()
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = 10.0
                value_206 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_205,))
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_204, value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = 0.0
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_210,))
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_209, value_212)
                value_214 = value_213
                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_214,))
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
            try:
                value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_216)
                return value_216
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f04fb6f6a = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f04fb6f6a(state, local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3, local_t2p_l253_976a7ba71d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f04fb6f6a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f04fb6f6a, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f04fb6f6a:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f04fb6f6a = True
    with state._heap.frame(state, (local_t2p_l249_fdaedc4341_0, local_t2p_l250_56655f14ae_1, local_t2p_l251_ee109d0e5e_2, local_t2p_l252_8ef0626be3_3, local_t2p_l253_976a7ba71d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("caps")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l254_9eb1c5a67d_8 = value_8
                _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("cap")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l255_f3b5395029_12 = value_12
                _roots.scopes[-1].append(local_t2p_l255_f3b5395029_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("parse")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l256_f6bd75e590_16 = value_16
                _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l254_9eb1c5a67d_8
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l257_5f50f1db47_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l257_5f50f1db47_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l257_5f50f1db47_22
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = "sizeCaps"
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l258_e93f55970c_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l258_e93f55970c_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_31 = local_t2p_l257_5f50f1db47_22
                        value_32 = _Cell(value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = local_t2p_l258_e93f55970c_29
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                        _stmt_stack[-1].append(value_35)
                        local_t2p_l259_a965fa378c_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l259_a965fa378c_35)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_37 = local_t2p_l259_a965fa378c_35
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = local_t2p_l257_5f50f1db47_22
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = local_t2p_l258_e93f55970c_29
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l252_8ef0626be3_3.get()
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell("_zod")
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_44, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell("def")
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("checks")
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = _roots.keep(_Vector([value_53], 1))
                            local_t2p_l260_14554628c3_54 = _roots.bind(_Cell(value_54))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_56 = _roots.keep(local_t2p_l260_14554628c3_54)
                        value_57 = value_56
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_58)
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_61)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_63 = local_t2p_l254_9eb1c5a67d_8
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell("length")
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_66, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_69)
                value_71 = not (value_70)
                value_72 = value_71
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_72,))
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                if value_75:
                    try:
                        value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_76)
                        return value_76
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
                value_77 = local_t2p_l255_f3b5395029_12
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_79 = _Cell("Math")
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(True)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_79, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l261_2cf8e99793_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l261_2cf8e99793_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l261_2cf8e99793_81
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = "min"
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_84, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l262_1a84a42345_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l262_1a84a42345_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_90 = local_t2p_l261_2cf8e99793_81
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = local_t2p_l262_1a84a42345_88
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_91, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l263_8a9df07565_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l263_8a9df07565_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = local_t2p_l263_8a9df07565_94
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l261_2cf8e99793_81
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    value_100 = local_t2p_l262_1a84a42345_88
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    with _roots.heap.scope_context:
                        try:
                            value_102 = _Vector([], 0)
                            local_t2p_l264_f5e4a8caf5_102 = _roots.bind(_Cell(value_102))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_104 = _roots.keep(local_t2p_l264_f5e4a8caf5_102)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l254_9eb1c5a67d_8
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                                    _stmt_stack[-1].append(value_108)
                                    local_t2p_l265_b22032509d_108 = value_108
                                    _roots.scopes[-1].append(local_t2p_l265_b22032509d_108)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_110 = local_t2p_l265_b22032509d_108
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = "map"
                                    value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_111, value_114)
                                    _stmt_stack[-1].append(value_115)
                                    local_t2p_l266_fee92970db_115 = value_115
                                    _roots.scopes[-1].append(local_t2p_l266_fee92970db_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l265_b22032509d_108
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = local_t2p_l266_fee92970db_115
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_118, value_120)
                                    _stmt_stack[-1].append(value_121)
                                    local_t2p_l267_652bd99482_121 = value_121
                                    _roots.scopes[-1].append(local_t2p_l267_652bd99482_121)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_123 = local_t2p_l267_652bd99482_121
                                value_124 = _Cell(value_123)
                                _stmt_stack[-1].append(value_124)
                                value_125 = local_t2p_l265_b22032509d_108
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l266_fee92970db_115
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_129 = _Cell("")
                                        _stmt_stack[-1].append(value_129)
                                        value_130 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell("(c) => c[0]")
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = _Cell(False)
                                        _stmt_stack[-1].append(value_132)
                                        value_133 = _Cell(True)
                                        _stmt_stack[-1].append(value_133)
                                        def value_134():
                                            def invoke(argument0, argument1, argument2, argument3):
                                                return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                            def clone():
                                                return value_134()
                                            return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_78c4ed693f), (state, ))
                                        value_135 = _roots.keep(value_134())
                                        value_136 = _Cell(value_135)
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_129, value_130, value_131, value_132, value_133, value_136)
                                        _stmt_stack[-1].append(value_137)
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _roots.keep(_Vector([value_138], 1))
                                        local_t2p_l268_7121389634_139 = _roots.bind(_Cell(value_139))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_141 = _roots.keep(local_t2p_l268_7121389634_139)
                                    value_142 = value_141
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_124, value_126, value_128, value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = value_144
                            value_146 = _Cell(value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_105, value_146)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_148 = _roots.keep(local_t2p_l264_f5e4a8caf5_102)
                        value_149 = value_148
                    value_150 = _Cell(value_149)
                    _stmt_stack[-1].append(value_150)
                    value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_97, value_99, value_101, value_150)
                    _stmt_stack[-1].append(value_151)
                    value_152 = value_151
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_153)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_155 = local_t2p_l256_f6bd75e590_16
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = local_t2p_l252_8ef0626be3_3.get()
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = _Cell("_zod")
                _stmt_stack[-1].append(value_159)
                value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("parse")
                _stmt_stack[-1].append(value_162)
                value_163 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_161, value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_164)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_166 = local_t2p_l252_8ef0626be3_3.get()
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("_zod")
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                        _stmt_stack[-1].append(value_169)
                        local_t2p_l269_2fffba3d24_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l269_2fffba3d24_169)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_171 = "parse"
                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                        local_t2p_l270_e75ef8568a_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l270_e75ef8568a_172)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_174 = _Cell("")
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(2.0)
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell("(payload, ctx) => {\n        const n = size(payload.value);\n        if (n > cap && !ctx?.skipChecks && ctx?.direction !== \"backward\") {\n            for (const [max, ch] of util.sizeCaps(inst._zod.def.checks)) {\n                if (n > max && ch._zod.def.when(payload)) {\n                    const start = payload.issues.length;\n                    ch._zod.check(payload);\n                    // the value is still the raw input, so no later check may read it\n                    payload.issues[start].continue = false;\n                    util.attachSchema(payload.issues, start, inst);\n                    return payload;\n                }\n            }\n        }\n        return parse(payload, ctx);\n    }")
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(False)
                            _stmt_stack[-1].append(value_177)
                            value_178 = _Cell(True)
                            _stmt_stack[-1].append(value_178)
                            value_179 = local_t2p_l252_8ef0626be3_3.get()
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(value_179)
                            _stmt_stack[-1].append(value_180)
                            value_181 = local_t2p_l253_976a7ba71d_4.get()
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l255_f3b5395029_12
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l256_f6bd75e590_16
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            def value_187(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_188 = capture0.get()
                                    value_189 = _storage._copy_e18b50ad06c684(value_188, True)
                                    value_190 = _Cell(value_189)
                                    value_191 = capture1.get()
                                    value_192 = _storage._copy_e18b50ad06c684(value_191, True)
                                    value_193 = _Cell(value_192)
                                    value_194 = capture2.get()
                                    value_195 = _Cell(value_194)
                                    value_196 = capture3.get()
                                    value_197 = _Cell(value_196)
                                    return value_187(value_190, value_193, value_195, value_197)
                                return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_7232d654b6), (state, capture0, capture1, capture2, capture3,))
                            value_198 = _roots.keep(value_187(value_180, value_182, value_184, value_186))
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_174, value_175, value_176, value_177, value_178, value_199)
                            _stmt_stack[-1].append(value_200)
                            local_t2p_l271_bf8de92c10_200 = value_200
                            _roots.scopes[-1].append(local_t2p_l271_bf8de92c10_200)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_202 = local_t2p_l269_2fffba3d24_169
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = local_t2p_l270_e75ef8568a_172
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = local_t2p_l271_bf8de92c10_200
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            value_208 = _Cell(True)
                            _stmt_stack[-1].append(value_208)
                            value_209 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_203, value_205, value_207, value_208)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_210 = local_t2p_l271_bf8de92c10_200
                        value_211 = value_210
                    value_212 = _roots.keep(value_211)
            except (_Return, _Thrown) as _stmt_error:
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
                value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_213)
                return value_213
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e59f599b61 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e59f599b61(state, local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4, local_t2p_l370_2b87c65c33_5, local_t2p_l371_6ecd3c440e_6, local_t2p_l372_e9c71ca793_7, local_t2p_l373_fd1ef3ff75_8, local_t2p_l374_9ec5c4477e_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e59f599b61"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e59f599b61, unit_232313f05355, unit_27fa1200fdb8, unit_31a6101285ef, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_571c9e1ba29a, unit_5f1acd6a945c, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f22fe843b75e, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e59f599b61:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e59f599b61 = True
    with state._heap.frame(state, (local_t2p_l365_dc11485d25_0, local_t2p_l366_a68c10f84e_1, local_t2p_l367_14d9630820_2, local_t2p_l368_362cc58a57_3, local_t2p_l369_94f30f14f9_4, local_t2p_l370_2b87c65c33_5, local_t2p_l371_6ecd3c440e_6, local_t2p_l372_e9c71ca793_7, local_t2p_l373_fd1ef3ff75_8, local_t2p_l374_9ec5c4477e_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("unrecognized")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l375_d66d67585e_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("keySet")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l376_fb16f85676_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("_catchall")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l377_3c3776ac74_21 = _roots.bind(_Cell(value_21))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("t")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l378_4cbf8bf8ea_25 = _roots.bind(_Cell(value_25))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = _Cell("optin")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l379_bc5cb47596_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_31 = _Cell("optout")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l380_2a14d53fa9_33 = _roots.bind(_Cell(value_33))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_35 = _Cell("seen")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                local_t2p_l381_1f63369ed3_37 = _roots.bind(_Cell(value_37))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_39 = local_t2p_l375_d66d67585e_13.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                with _roots.heap.scope_context:
                    try:
                        value_41 = _Vector([], 0)
                        local_t2p_l382_eec980ca0d_41 = _roots.bind(_Cell(value_41))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l382_eec980ca0d_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l376_fb16f85676_17.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l372_e9c71ca793_7.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("keySet")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_50, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l377_3c3776ac74_21.get()
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = local_t2p_l372_e9c71ca793_7.get()
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("catchall")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell("_zod")
                _stmt_stack[-1].append(value_64)
                value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_58, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = local_t2p_l378_4cbf8bf8ea_25.get()
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = local_t2p_l377_3c3776ac74_21.get()
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell("def")
                _stmt_stack[-1].append(value_74)
                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell("type")
                _stmt_stack[-1].append(value_77)
                value_78 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_69, value_79)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_81 = local_t2p_l379_bc5cb47596_29.get()
                _stmt_stack[-1].append(value_81)
                value_82 = _Cell(value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = local_t2p_l377_3c3776ac74_21.get()
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("optin")
                _stmt_stack[-1].append(value_87)
                value_88 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_86, value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_82, value_89)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_91 = local_t2p_l380_2a14d53fa9_33.get()
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = local_t2p_l377_3c3776ac74_21.get()
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell("optout")
                _stmt_stack[-1].append(value_97)
                value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_92, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l381_1f63369ed3_37.get()
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = 0.0
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_103,))
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_102, value_105)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_107 = _Cell("key")
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(False)
                        _stmt_stack[-1].append(value_108)
                        value_109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_107, value_108)
                        _stmt_stack[-1].append(value_109)
                        local_t2p_l383_c3ad26a57c_109 = value_109
                        _roots.scopes[-1].append(local_t2p_l383_c3ad26a57c_109)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_111 = local_t2p_l369_94f30f14f9_4.get()
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l384_0b8bfe78f7_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l384_0b8bfe78f7_113)
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_115 = local_t2p_l384_0b8bfe78f7_113
                                value_116 = _Cell(value_115)
                                _stmt_stack[-1].append(value_116)
                                value_117 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_116)
                                value_118 = value_117
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_118:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_119 = _Cell("key")
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = _Cell(False)
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_119, value_120)
                                        _stmt_stack[-1].append(value_121)
                                        local_t2p_l385_56d5c46ce1_121 = _roots.bind(_Cell(value_121))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_123 = local_t2p_l385_56d5c46ce1_121.get()
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = _Cell(value_123)
                                        _stmt_stack[-1].append(value_124)
                                        value_125 = local_t2p_l384_0b8bfe78f7_113
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_126)
                                        _stmt_stack[-1].append(value_127)
                                        value_128 = _Cell(value_127)
                                        _stmt_stack[-1].append(value_128)
                                        value_129 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_124, value_128)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_130 = _Cell("r")
                                        _stmt_stack[-1].append(value_130)
                                        value_131 = _Cell(False)
                                        _stmt_stack[-1].append(value_131)
                                        value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_130, value_131)
                                        _stmt_stack[-1].append(value_132)
                                        local_t2p_l386_24bcf44e94_132 = _roots.bind(_Cell(value_132))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        def value_134():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_135 = local_t2p_l374_9ec5c4477e_9.get()
                                                    local_t2p_l387_4172b1a838_135 = value_135
                                                    _roots.scopes[-1].append(local_t2p_l387_4172b1a838_135)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_137 = local_t2p_l387_4172b1a838_135
                                                value_138 = _Cell(value_137)
                                                _stmt_stack[-1].append(value_138)
                                                value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_138)
                                                if value_139:
                                                    value_141 = local_t2p_l370_2b87c65c33_5.get()
                                                    _stmt_stack[-1].append(value_141)
                                                    value_142 = _Cell(value_141)
                                                    _stmt_stack[-1].append(value_142)
                                                    value_143 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_143)
                                                    value_144 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_142, value_143)
                                                    _stmt_stack[-1].append(value_144)
                                                    value_145 = _Cell(value_144)
                                                    _stmt_stack[-1].append(value_145)
                                                    value_146 = _Cell("length")
                                                    _stmt_stack[-1].append(value_146)
                                                    value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                                                    _stmt_stack[-1].append(value_147)
                                                    value_148 = _Cell(value_147)
                                                    _stmt_stack[-1].append(value_148)
                                                    value_149 = local_t2p_l381_1f63369ed3_37.get()
                                                    _stmt_stack[-1].append(value_149)
                                                    value_150 = _Cell(value_149)
                                                    _stmt_stack[-1].append(value_150)
                                                    value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                                                    _stmt_stack[-1].append(value_151)
                                                    value_152 = _Cell(value_151)
                                                    _stmt_stack[-1].append(value_152)
                                                    value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_148, value_152)
                                                    value_154 = not (value_153)
                                                    value_155 = value_154
                                                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_155,))
                                                    _stmt_stack[-1].append(value_156)
                                                    value_140 = value_156
                                                else:
                                                    value_157 = local_t2p_l387_4172b1a838_135
                                                    value_140 = value_157
                                                value_158 = _roots.keep(value_140)
                                            return value_158
                                        value_159 = _roots.keep(value_134())
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_160)
                                        if value_161:
                                            def value_162():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_163 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = _Cell(value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            local_t2p_l388_6f31287587_165 = value_165
                                                            _roots.scopes[-1].append(local_t2p_l388_6f31287587_165)
                                                        with _roots.heap.statement_context:
                                                            value_167 = local_t2p_l388_6f31287587_165
                                                            value_168 = _Cell(value_167)
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = "aborted"
                                                            value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_168, value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            local_t2p_l389_3da7494dc8_172 = value_172
                                                            _roots.scopes[-1].append(local_t2p_l389_3da7494dc8_172)
                                                        with _roots.heap.statement_context:
                                                            value_174 = local_t2p_l388_6f31287587_165
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = local_t2p_l389_3da7494dc8_172
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_175, value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            local_t2p_l390_a7b6cdc305_178 = value_178
                                                            _roots.scopes[-1].append(local_t2p_l390_a7b6cdc305_178)
                                                        value_180 = local_t2p_l390_a7b6cdc305_178
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = local_t2p_l388_6f31287587_165
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = local_t2p_l389_3da7494dc8_172
                                                        value_185 = _Cell(value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_186 = local_t2p_l370_2b87c65c33_5.get()
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = local_t2p_l381_1f63369ed3_37.get()
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = _roots.keep(_Vector([value_187, value_191], 2))
                                                                local_t2p_l391_0a6d4143c5_192 = _roots.bind(_Cell(value_192))
                                                            value_194 = _roots.keep(local_t2p_l391_0a6d4143c5_192)
                                                            value_195 = value_194
                                                        value_196 = _Cell(value_195)
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_181, value_183, value_185, value_196)
                                                        _stmt_stack[-1].append(value_197)
                                                        value_198 = value_197
                                                    value_199 = _Cell(value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_199)
                                                    if value_200:
                                                        with _roots.heap.statement_context:
                                                            raise _Break()
                                                    else:
                                                        pass
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_201 = local_t2p_l370_2b87c65c33_5.get()
                                                                _stmt_stack[-1].append(value_201)
                                                                value_202 = _Cell(value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                                value_203 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_202, value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = _Cell(value_204)
                                                                _stmt_stack[-1].append(value_205)
                                                                value_206 = _Cell("length")
                                                                _stmt_stack[-1].append(value_206)
                                                                value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_205, value_206)
                                                                _stmt_stack[-1].append(value_207)
                                                                local_t2p_l392_0156687b58_207 = value_207
                                                                _roots.scopes[-1].append(local_t2p_l392_0156687b58_207)
                                                            with _roots.heap.statement_context:
                                                                value_209 = local_t2p_l381_1f63369ed3_37.get()
                                                                _stmt_stack[-1].append(value_209)
                                                                value_210 = _Cell(value_209)
                                                                _stmt_stack[-1].append(value_210)
                                                                value_211 = local_t2p_l392_0156687b58_207
                                                                value_212 = _Cell(value_211)
                                                                _stmt_stack[-1].append(value_212)
                                                                value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_210, value_212)
                                                            value_214 = local_t2p_l392_0156687b58_207
                                                            value_215 = value_214
                                                        value_216 = _roots.keep(value_215)
                                            value_162()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        def value_217():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_218 = local_t2p_l376_fb16f85676_17.get()
                                                    _stmt_stack[-1].append(value_218)
                                                    value_219 = _Cell(value_218)
                                                    _stmt_stack[-1].append(value_219)
                                                    value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                                    _stmt_stack[-1].append(value_220)
                                                    local_t2p_l393_684f42a4bb_220 = value_220
                                                    _roots.scopes[-1].append(local_t2p_l393_684f42a4bb_220)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_222 = local_t2p_l393_684f42a4bb_220
                                                    value_223 = _Cell(value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = "has"
                                                    value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_223, value_226)
                                                    _stmt_stack[-1].append(value_227)
                                                    local_t2p_l394_ee865972b1_227 = value_227
                                                    _roots.scopes[-1].append(local_t2p_l394_ee865972b1_227)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_229 = local_t2p_l393_684f42a4bb_220
                                                    value_230 = _Cell(value_229)
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = local_t2p_l394_ee865972b1_227
                                                    value_232 = _Cell(value_231)
                                                    _stmt_stack[-1].append(value_232)
                                                    value_233 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_230, value_232)
                                                    _stmt_stack[-1].append(value_233)
                                                    local_t2p_l395_a63f6b0a08_233 = value_233
                                                    _roots.scopes[-1].append(local_t2p_l395_a63f6b0a08_233)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_235 = local_t2p_l395_a63f6b0a08_233
                                                value_236 = _Cell(value_235)
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = local_t2p_l393_684f42a4bb_220
                                                value_238 = _Cell(value_237)
                                                _stmt_stack[-1].append(value_238)
                                                value_239 = local_t2p_l394_ee865972b1_227
                                                value_240 = _Cell(value_239)
                                                _stmt_stack[-1].append(value_240)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_241 = local_t2p_l385_56d5c46ce1_121.get()
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = _Cell(value_241)
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = _Cell(value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = _roots.keep(_Vector([value_244], 1))
                                                        local_t2p_l396_9ca710b6bd_245 = _roots.bind(_Cell(value_245))
                                                    value_247 = _roots.keep(local_t2p_l396_9ca710b6bd_245)
                                                    value_248 = value_247
                                                value_249 = _Cell(value_248)
                                                _stmt_stack[-1].append(value_249)
                                                value_250 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_236, value_238, value_240, value_249)
                                                _stmt_stack[-1].append(value_250)
                                                value_251 = value_250
                                            return value_251
                                        value_252 = _roots.keep(value_217())
                                        value_253 = _Cell(value_252)
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_253)
                                        if value_254:
                                            def value_255():
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_255()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_256 = local_t2p_l385_56d5c46ce1_121.get()
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _Cell(value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_257)
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = _Cell(value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = "__proto__"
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
                                            def value_268():
                                                with _roots.heap.statement_context:
                                                    value_269 = local_t2p_l378_4cbf8bf8ea_25.get()
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = _Cell(value_269)
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_270)
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = _Cell(value_271)
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = "never"
                                                    value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = _Cell(value_274)
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_272, value_275)
                                                    value_277 = value_276
                                                    value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_277,))
                                                    _stmt_stack[-1].append(value_278)
                                                    value_279 = _Cell(value_278)
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_279)
                                                    if value_280:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_281 = local_t2p_l375_d66d67585e_13.get()
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = _Cell(value_281)
                                                                    _stmt_stack[-1].append(value_282)
                                                                    value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                                                    _stmt_stack[-1].append(value_283)
                                                                    local_t2p_l397_42544d1d8d_283 = value_283
                                                                    _roots.scopes[-1].append(local_t2p_l397_42544d1d8d_283)
                                                                with _roots.heap.statement_context:
                                                                    value_285 = local_t2p_l397_42544d1d8d_283
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = "push"
                                                                    value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                                                                    _stmt_stack[-1].append(value_288)
                                                                    value_289 = _Cell(value_288)
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_286, value_289)
                                                                    _stmt_stack[-1].append(value_290)
                                                                    local_t2p_l398_6356d2a8f4_290 = value_290
                                                                    _roots.scopes[-1].append(local_t2p_l398_6356d2a8f4_290)
                                                                with _roots.heap.statement_context:
                                                                    value_292 = local_t2p_l397_42544d1d8d_283
                                                                    value_293 = _Cell(value_292)
                                                                    _stmt_stack[-1].append(value_293)
                                                                    value_294 = local_t2p_l398_6356d2a8f4_290
                                                                    value_295 = _Cell(value_294)
                                                                    _stmt_stack[-1].append(value_295)
                                                                    value_296 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_293, value_295)
                                                                    _stmt_stack[-1].append(value_296)
                                                                    local_t2p_l399_3667e9a70a_296 = value_296
                                                                    _roots.scopes[-1].append(local_t2p_l399_3667e9a70a_296)
                                                                value_298 = local_t2p_l399_3667e9a70a_296
                                                                value_299 = _Cell(value_298)
                                                                _stmt_stack[-1].append(value_299)
                                                                value_300 = local_t2p_l397_42544d1d8d_283
                                                                value_301 = _Cell(value_300)
                                                                _stmt_stack[-1].append(value_301)
                                                                value_302 = local_t2p_l398_6356d2a8f4_290
                                                                value_303 = _Cell(value_302)
                                                                _stmt_stack[-1].append(value_303)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_304 = local_t2p_l385_56d5c46ce1_121.get()
                                                                        _stmt_stack[-1].append(value_304)
                                                                        value_305 = _Cell(value_304)
                                                                        _stmt_stack[-1].append(value_305)
                                                                        value_306 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_305)
                                                                        _stmt_stack[-1].append(value_306)
                                                                        value_307 = _Cell(value_306)
                                                                        _stmt_stack[-1].append(value_307)
                                                                        value_308 = _roots.keep(_Vector([value_307], 1))
                                                                        local_t2p_l400_502dc902b0_308 = _roots.bind(_Cell(value_308))
                                                                    value_310 = _roots.keep(local_t2p_l400_502dc902b0_308)
                                                                    value_311 = value_310
                                                                value_312 = _Cell(value_311)
                                                                _stmt_stack[-1].append(value_312)
                                                                value_313 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_299, value_301, value_303, value_312)
                                                                _stmt_stack[-1].append(value_313)
                                                                value_314 = value_313
                                                    else:
                                                        pass
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_268()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_315 = local_t2p_l378_4cbf8bf8ea_25.get()
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = _Cell(value_315)
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = _Cell(value_317)
                                        _stmt_stack[-1].append(value_318)
                                        value_319 = "never"
                                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _Cell(value_320)
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_318, value_321)
                                        value_323 = value_322
                                        value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_323,))
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = _Cell(value_324)
                                        _stmt_stack[-1].append(value_325)
                                        value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_325)
                                        if value_326:
                                            def value_327():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_328 = local_t2p_l375_d66d67585e_13.get()
                                                            _stmt_stack[-1].append(value_328)
                                                            value_329 = _Cell(value_328)
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_329)
                                                            _stmt_stack[-1].append(value_330)
                                                            local_t2p_l401_708029a851_330 = value_330
                                                            _roots.scopes[-1].append(local_t2p_l401_708029a851_330)
                                                        with _roots.heap.statement_context:
                                                            value_332 = local_t2p_l401_708029a851_330
                                                            value_333 = _Cell(value_332)
                                                            _stmt_stack[-1].append(value_333)
                                                            value_334 = "push"
                                                            value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
                                                            _stmt_stack[-1].append(value_335)
                                                            value_336 = _Cell(value_335)
                                                            _stmt_stack[-1].append(value_336)
                                                            value_337 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_333, value_336)
                                                            _stmt_stack[-1].append(value_337)
                                                            local_t2p_l402_f15f260e94_337 = value_337
                                                            _roots.scopes[-1].append(local_t2p_l402_f15f260e94_337)
                                                        with _roots.heap.statement_context:
                                                            value_339 = local_t2p_l401_708029a851_330
                                                            value_340 = _Cell(value_339)
                                                            _stmt_stack[-1].append(value_340)
                                                            value_341 = local_t2p_l402_f15f260e94_337
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_340, value_342)
                                                            _stmt_stack[-1].append(value_343)
                                                            local_t2p_l403_6b35d8057f_343 = value_343
                                                            _roots.scopes[-1].append(local_t2p_l403_6b35d8057f_343)
                                                        value_345 = local_t2p_l403_6b35d8057f_343
                                                        value_346 = _Cell(value_345)
                                                        _stmt_stack[-1].append(value_346)
                                                        value_347 = local_t2p_l401_708029a851_330
                                                        value_348 = _Cell(value_347)
                                                        _stmt_stack[-1].append(value_348)
                                                        value_349 = local_t2p_l402_f15f260e94_337
                                                        value_350 = _Cell(value_349)
                                                        _stmt_stack[-1].append(value_350)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_351 = local_t2p_l385_56d5c46ce1_121.get()
                                                                _stmt_stack[-1].append(value_351)
                                                                value_352 = _Cell(value_351)
                                                                _stmt_stack[-1].append(value_352)
                                                                value_353 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_352)
                                                                _stmt_stack[-1].append(value_353)
                                                                value_354 = _Cell(value_353)
                                                                _stmt_stack[-1].append(value_354)
                                                                value_355 = _roots.keep(_Vector([value_354], 1))
                                                                local_t2p_l404_5f22ac6c13_355 = _roots.bind(_Cell(value_355))
                                                            value_357 = _roots.keep(local_t2p_l404_5f22ac6c13_355)
                                                            value_358 = value_357
                                                        value_359 = _Cell(value_358)
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_346, value_348, value_350, value_359)
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = value_360
                                                _stmt_stack.append([])
                                                try:
                                                    raise _Continue()
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_327()
                                        else:
                                            pass
                                    with _roots.heap.statement_context:
                                        value_362 = local_t2p_l386_24bcf44e94_132.get()
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = _Cell(value_362)
                                        _stmt_stack[-1].append(value_363)
                                        def value_364():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_365 = local_t2p_l377_3c3776ac74_21.get()
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = _Cell(value_365)
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                                                    _stmt_stack[-1].append(value_367)
                                                    local_t2p_l405_1e5446f27f_367 = value_367
                                                    _roots.scopes[-1].append(local_t2p_l405_1e5446f27f_367)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_369 = local_t2p_l405_1e5446f27f_367
                                                    value_370 = _Cell(value_369)
                                                    _stmt_stack[-1].append(value_370)
                                                    value_371 = "run"
                                                    value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                                                    _stmt_stack[-1].append(value_372)
                                                    value_373 = _Cell(value_372)
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_370, value_373)
                                                    _stmt_stack[-1].append(value_374)
                                                    local_t2p_l406_d8306e591d_374 = value_374
                                                    _roots.scopes[-1].append(local_t2p_l406_d8306e591d_374)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_376 = local_t2p_l405_1e5446f27f_367
                                                    value_377 = _Cell(value_376)
                                                    _stmt_stack[-1].append(value_377)
                                                    value_378 = local_t2p_l406_d8306e591d_374
                                                    value_379 = _Cell(value_378)
                                                    _stmt_stack[-1].append(value_379)
                                                    value_380 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_377, value_379)
                                                    _stmt_stack[-1].append(value_380)
                                                    local_t2p_l407_abe4c55afc_380 = value_380
                                                    _roots.scopes[-1].append(local_t2p_l407_abe4c55afc_380)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_382 = local_t2p_l407_abe4c55afc_380
                                                value_383 = _Cell(value_382)
                                                _stmt_stack[-1].append(value_383)
                                                value_384 = local_t2p_l405_1e5446f27f_367
                                                value_385 = _Cell(value_384)
                                                _stmt_stack[-1].append(value_385)
                                                value_386 = local_t2p_l406_d8306e591d_374
                                                value_387 = _Cell(value_386)
                                                _stmt_stack[-1].append(value_387)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_388 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_388)
                                                                local_t2p_l408_0278637f05_388 = value_388
                                                                _roots.scopes[-1].append(local_t2p_l408_0278637f05_388)
                                                            with _roots.heap.statement_context:
                                                                value_390 = local_t2p_l408_0278637f05_388
                                                                value_391 = _Cell(value_390)
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = _Cell("value")
                                                                _stmt_stack[-1].append(value_392)
                                                                value_393 = local_t2p_l369_94f30f14f9_4.get()
                                                                _stmt_stack[-1].append(value_393)
                                                                value_394 = _Cell(value_393)
                                                                _stmt_stack[-1].append(value_394)
                                                                value_395 = local_t2p_l385_56d5c46ce1_121.get()
                                                                _stmt_stack[-1].append(value_395)
                                                                value_396 = _Cell(value_395)
                                                                _stmt_stack[-1].append(value_396)
                                                                value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                                                                _stmt_stack[-1].append(value_397)
                                                                value_398 = _Cell(value_397)
                                                                _stmt_stack[-1].append(value_398)
                                                                value_399 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_394, value_398)
                                                                _stmt_stack[-1].append(value_399)
                                                                value_400 = _Cell(value_399)
                                                                _stmt_stack[-1].append(value_400)
                                                                value_401 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_391, value_392, value_400)
                                                            with _roots.heap.statement_context:
                                                                value_402 = local_t2p_l408_0278637f05_388
                                                                value_403 = _Cell(value_402)
                                                                _stmt_stack[-1].append(value_403)
                                                                value_404 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_404)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_405 = _Vector([], 0)
                                                                        local_t2p_l409_9f61996219_405 = _roots.bind(_Cell(value_405))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_407 = _roots.keep(local_t2p_l409_9f61996219_405)
                                                                    value_408 = value_407
                                                                value_409 = _Cell(value_408)
                                                                _stmt_stack[-1].append(value_409)
                                                                value_410 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_409)
                                                                _stmt_stack[-1].append(value_410)
                                                                value_411 = _Cell(value_410)
                                                                _stmt_stack[-1].append(value_411)
                                                                value_412 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_403, value_404, value_411)
                                                            value_413 = local_t2p_l408_0278637f05_388
                                                            value_414 = value_413
                                                        value_415 = _Cell(value_414)
                                                        _stmt_stack[-1].append(value_415)
                                                        value_416 = local_t2p_l371_6ecd3c440e_6.get()
                                                        _stmt_stack[-1].append(value_416)
                                                        value_417 = _Cell(value_416)
                                                        _stmt_stack[-1].append(value_417)
                                                        value_418 = _roots.keep(_Vector([value_415, value_417], 2))
                                                        local_t2p_l410_988862de5b_418 = _roots.bind(_Cell(value_418))
                                                    value_420 = _roots.keep(local_t2p_l410_988862de5b_418)
                                                    value_421 = value_420
                                                value_422 = _Cell(value_421)
                                                _stmt_stack[-1].append(value_422)
                                                value_423 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_383, value_385, value_387, value_422)
                                                _stmt_stack[-1].append(value_423)
                                                value_424 = value_423
                                            return value_424
                                        value_425 = _roots.keep(value_364())
                                        value_426 = _Cell(value_425)
                                        _stmt_stack[-1].append(value_426)
                                        value_427 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_363, value_426)
                                    with _roots.heap.statement_context:
                                        value_428 = local_t2p_l386_24bcf44e94_132.get()
                                        _stmt_stack[-1].append(value_428)
                                        value_429 = _Cell(value_428)
                                        _stmt_stack[-1].append(value_429)
                                        value_430 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_429)
                                        _stmt_stack[-1].append(value_430)
                                        value_431 = _Cell(value_430)
                                        _stmt_stack[-1].append(value_431)
                                        value_432 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_432)
                                        value_433 = _Cell(True)
                                        _stmt_stack[-1].append(value_433)
                                        value_434 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_432, value_433)
                                        _stmt_stack[-1].append(value_434)
                                        value_435 = _Cell(value_434)
                                        _stmt_stack[-1].append(value_435)
                                        value_436 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_431, value_435)
                                        value_437 = value_436
                                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_437,))
                                        _stmt_stack[-1].append(value_438)
                                        value_439 = _Cell(value_438)
                                        _stmt_stack[-1].append(value_439)
                                        value_440 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_439)
                                        if value_440:
                                            def value_441():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_442 = local_t2p_l368_362cc58a57_3.get()
                                                            local_t2p_l411_d1da75cbbd_442 = value_442
                                                            _roots.scopes[-1].append(local_t2p_l411_d1da75cbbd_442)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_444 = local_t2p_l411_d1da75cbbd_442
                                                            value_445 = _Cell(value_444)
                                                            _stmt_stack[-1].append(value_445)
                                                            value_446 = "push"
                                                            value_447 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_446,))
                                                            _stmt_stack[-1].append(value_447)
                                                            value_448 = _Cell(value_447)
                                                            _stmt_stack[-1].append(value_448)
                                                            value_449 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_445, value_448)
                                                            _stmt_stack[-1].append(value_449)
                                                            local_t2p_l412_d6f2a82f83_449 = value_449
                                                            _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_449)
                                                        with _roots.heap.statement_context:
                                                            value_451 = local_t2p_l411_d1da75cbbd_442
                                                            value_452 = _Cell(value_451)
                                                            _stmt_stack[-1].append(value_452)
                                                            value_453 = local_t2p_l412_d6f2a82f83_449
                                                            value_454 = _Cell(value_453)
                                                            _stmt_stack[-1].append(value_454)
                                                            value_455 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_452, value_454)
                                                            _stmt_stack[-1].append(value_455)
                                                            local_t2p_l413_db0194291d_455 = value_455
                                                            _roots.scopes[-1].append(local_t2p_l413_db0194291d_455)
                                                        value_457 = local_t2p_l413_db0194291d_455
                                                        value_458 = _Cell(value_457)
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = local_t2p_l411_d1da75cbbd_442
                                                        value_460 = _Cell(value_459)
                                                        _stmt_stack[-1].append(value_460)
                                                        value_461 = local_t2p_l412_d6f2a82f83_449
                                                        value_462 = _Cell(value_461)
                                                        _stmt_stack[-1].append(value_462)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_463 = local_t2p_l386_24bcf44e94_132.get()
                                                                        _stmt_stack[-1].append(value_463)
                                                                        value_464 = _Cell(value_463)
                                                                        _stmt_stack[-1].append(value_464)
                                                                        value_465 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_464)
                                                                        _stmt_stack[-1].append(value_465)
                                                                        local_t2p_l414_2e85eb511f_465 = value_465
                                                                        _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_465)
                                                                    with _roots.heap.statement_context:
                                                                        value_467 = local_t2p_l414_2e85eb511f_465
                                                                        value_468 = _Cell(value_467)
                                                                        _stmt_stack[-1].append(value_468)
                                                                        value_469 = "then"
                                                                        value_470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_469,))
                                                                        _stmt_stack[-1].append(value_470)
                                                                        value_471 = _Cell(value_470)
                                                                        _stmt_stack[-1].append(value_471)
                                                                        value_472 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_468, value_471)
                                                                        _stmt_stack[-1].append(value_472)
                                                                        local_t2p_l415_301f0c8f2d_472 = value_472
                                                                        _roots.scopes[-1].append(local_t2p_l415_301f0c8f2d_472)
                                                                    with _roots.heap.statement_context:
                                                                        value_474 = local_t2p_l414_2e85eb511f_465
                                                                        value_475 = _Cell(value_474)
                                                                        _stmt_stack[-1].append(value_475)
                                                                        value_476 = local_t2p_l415_301f0c8f2d_472
                                                                        value_477 = _Cell(value_476)
                                                                        _stmt_stack[-1].append(value_477)
                                                                        value_478 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_475, value_477)
                                                                        _stmt_stack[-1].append(value_478)
                                                                        local_t2p_l416_80449e707c_478 = value_478
                                                                        _roots.scopes[-1].append(local_t2p_l416_80449e707c_478)
                                                                    value_480 = local_t2p_l416_80449e707c_478
                                                                    value_481 = _Cell(value_480)
                                                                    _stmt_stack[-1].append(value_481)
                                                                    value_482 = local_t2p_l414_2e85eb511f_465
                                                                    value_483 = _Cell(value_482)
                                                                    _stmt_stack[-1].append(value_483)
                                                                    value_484 = local_t2p_l415_301f0c8f2d_472
                                                                    value_485 = _Cell(value_484)
                                                                    _stmt_stack[-1].append(value_485)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_486 = _Cell("")
                                                                            _stmt_stack[-1].append(value_486)
                                                                            value_487 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_487)
                                                                            value_488 = _Cell("(r) => handlePropertyResult(r, payload, key, input, optin, optout)")
                                                                            _stmt_stack[-1].append(value_488)
                                                                            value_489 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_489)
                                                                            value_490 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_490)
                                                                            value_491 = local_t2p_l369_94f30f14f9_4.get()
                                                                            _stmt_stack[-1].append(value_491)
                                                                            value_492 = _Cell(value_491)
                                                                            _stmt_stack[-1].append(value_492)
                                                                            value_493 = local_t2p_l370_2b87c65c33_5.get()
                                                                            _stmt_stack[-1].append(value_493)
                                                                            value_494 = _Cell(value_493)
                                                                            _stmt_stack[-1].append(value_494)
                                                                            value_495 = local_t2p_l379_bc5cb47596_29.get()
                                                                            _stmt_stack[-1].append(value_495)
                                                                            value_496 = _Cell(value_495)
                                                                            _stmt_stack[-1].append(value_496)
                                                                            value_497 = local_t2p_l380_2a14d53fa9_33.get()
                                                                            _stmt_stack[-1].append(value_497)
                                                                            value_498 = _Cell(value_497)
                                                                            _stmt_stack[-1].append(value_498)
                                                                            value_499 = local_t2p_l385_56d5c46ce1_121.get()
                                                                            _stmt_stack[-1].append(value_499)
                                                                            value_500 = _Cell(value_499)
                                                                            _stmt_stack[-1].append(value_500)
                                                                            def value_501(capture0, capture1, capture2, capture3, capture4):
                                                                                def invoke(argument5, argument6, argument7, argument8):
                                                                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_de434090b3(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                                                                def clone():
                                                                                    value_502 = capture0.get()
                                                                                    value_503 = _storage._copy_e18b50ad06c684(value_502, True)
                                                                                    value_504 = _Cell(value_503)
                                                                                    value_505 = capture1.get()
                                                                                    value_506 = _storage._copy_e18b50ad06c684(value_505, True)
                                                                                    value_507 = _Cell(value_506)
                                                                                    value_508 = capture2.get()
                                                                                    value_509 = _Cell(value_508)
                                                                                    value_510 = capture3.get()
                                                                                    value_511 = _Cell(value_510)
                                                                                    value_512 = capture4.get()
                                                                                    value_513 = _Cell(value_512)
                                                                                    return value_501(value_504, value_507, value_509, value_511, value_513)
                                                                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_de434090b3, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_de434090b3), (state, capture0, capture1, capture2, capture3, capture4,))
                                                                            value_514 = _roots.keep(value_501(value_492, value_494, value_496, value_498, value_500))
                                                                            value_515 = _Cell(value_514)
                                                                            _stmt_stack[-1].append(value_515)
                                                                            value_516 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_486, value_487, value_488, value_489, value_490, value_515)
                                                                            _stmt_stack[-1].append(value_516)
                                                                            value_517 = _Cell(value_516)
                                                                            _stmt_stack[-1].append(value_517)
                                                                            value_518 = _roots.keep(_Vector([value_517], 1))
                                                                            local_t2p_l417_d86c330bbb_518 = _roots.bind(_Cell(value_518))
                                                                        value_520 = _roots.keep(local_t2p_l417_d86c330bbb_518)
                                                                        value_521 = value_520
                                                                    value_522 = _Cell(value_521)
                                                                    _stmt_stack[-1].append(value_522)
                                                                    value_523 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_481, value_483, value_485, value_522)
                                                                    _stmt_stack[-1].append(value_523)
                                                                    value_524 = value_523
                                                                value_525 = _Cell(value_524)
                                                                _stmt_stack[-1].append(value_525)
                                                                value_526 = _roots.keep(_Vector([value_525], 1))
                                                                local_t2p_l418_86f5d81ddc_526 = _roots.bind(_Cell(value_526))
                                                            value_528 = _roots.keep(local_t2p_l418_86f5d81ddc_526)
                                                            value_529 = value_528
                                                        value_530 = _Cell(value_529)
                                                        _stmt_stack[-1].append(value_530)
                                                        value_531 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_458, value_460, value_462, value_530)
                                                        _stmt_stack[-1].append(value_531)
                                                        value_532 = value_531
                                            value_441()
                                        else:
                                            def value_533():
                                                with _roots.heap.statement_context:
                                                    value_534 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:33556")
                                                    _stmt_stack[-1].append(value_534)
                                                    value_535 = _Cell("handlePropertyResult")
                                                    _stmt_stack[-1].append(value_535)
                                                    value_536 = _Cell(6.0)
                                                    _stmt_stack[-1].append(value_536)
                                                    value_537 = _Cell("function handlePropertyResult(result, final, key, input, optin, optout) {\n    const isPresent = key in input;\n    const isOptionalOut = optout === \"optional\";\n    // The middle rung means \"absence permitted, nothing supplied in its place\", so an absent key contributes nothing — whatever the schema made of `undefined` is invented, not substituted. Only `optional` reaches this with a value: `defaulted` substitutes, and a schema that isn't optional-out has to keep the key.\n    if (!isPresent && isOptionalOut && optin === \"optional\") {\n        return;\n    }\n    if (result.issues.length) {\n        // For optional-in/out schemas, ignore errors on absent keys.\n        if (optin !== undefined && isOptionalOut && !isPresent) {\n            return;\n        }\n        final.issues.push(...util.prefixIssues(key, result.issues));\n    }\n    if (!isPresent && optin === undefined) {\n        if (!result.issues.length) {\n            final.issues.push({\n                code: \"invalid_type\",\n                expected: \"nonoptional\",\n                input: undefined,\n                path: [key],\n            });\n        }\n        return;\n    }\n    if (result.value === undefined) {\n        if (isPresent || (optin === \"defaulted\" && !isOptionalOut)) {\n            final.value[key] = undefined;\n        }\n    }\n    else {\n        final.value[key] = result.value;\n    }\n}")
                                                    _stmt_stack[-1].append(value_537)
                                                    value_538 = _Cell(True)
                                                    _stmt_stack[-1].append(value_538)
                                                    value_539 = _Cell(True)
                                                    _stmt_stack[-1].append(value_539)
                                                    def value_540():
                                                        def invoke(argument0, argument1, argument2, argument3):
                                                            return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                        def clone():
                                                            return value_540()
                                                        return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa), (state, ))
                                                    value_541 = _roots.keep(value_540())
                                                    value_542 = _Cell(value_541)
                                                    _stmt_stack[-1].append(value_542)
                                                    value_543 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_534, value_535, value_536, value_537, value_538, value_539, value_542)
                                                    _stmt_stack[-1].append(value_543)
                                                    value_544 = _Cell(value_543)
                                                    _stmt_stack[-1].append(value_544)
                                                    value_545 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_545)
                                                    value_546 = _Cell(value_545)
                                                    _stmt_stack[-1].append(value_546)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_547 = local_t2p_l386_24bcf44e94_132.get()
                                                            _stmt_stack[-1].append(value_547)
                                                            value_548 = _Cell(value_547)
                                                            _stmt_stack[-1].append(value_548)
                                                            value_549 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_548)
                                                            _stmt_stack[-1].append(value_549)
                                                            value_550 = _Cell(value_549)
                                                            _stmt_stack[-1].append(value_550)
                                                            value_551 = local_t2p_l370_2b87c65c33_5.get()
                                                            _stmt_stack[-1].append(value_551)
                                                            value_552 = _Cell(value_551)
                                                            _stmt_stack[-1].append(value_552)
                                                            value_553 = local_t2p_l385_56d5c46ce1_121.get()
                                                            _stmt_stack[-1].append(value_553)
                                                            value_554 = _Cell(value_553)
                                                            _stmt_stack[-1].append(value_554)
                                                            value_555 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_554)
                                                            _stmt_stack[-1].append(value_555)
                                                            value_556 = _Cell(value_555)
                                                            _stmt_stack[-1].append(value_556)
                                                            value_557 = local_t2p_l369_94f30f14f9_4.get()
                                                            _stmt_stack[-1].append(value_557)
                                                            value_558 = _Cell(value_557)
                                                            _stmt_stack[-1].append(value_558)
                                                            value_559 = local_t2p_l379_bc5cb47596_29.get()
                                                            _stmt_stack[-1].append(value_559)
                                                            value_560 = _Cell(value_559)
                                                            _stmt_stack[-1].append(value_560)
                                                            value_561 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_560)
                                                            _stmt_stack[-1].append(value_561)
                                                            value_562 = _Cell(value_561)
                                                            _stmt_stack[-1].append(value_562)
                                                            value_563 = local_t2p_l380_2a14d53fa9_33.get()
                                                            _stmt_stack[-1].append(value_563)
                                                            value_564 = _Cell(value_563)
                                                            _stmt_stack[-1].append(value_564)
                                                            value_565 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_564)
                                                            _stmt_stack[-1].append(value_565)
                                                            value_566 = _Cell(value_565)
                                                            _stmt_stack[-1].append(value_566)
                                                            value_567 = _roots.keep(_Vector([value_550, value_552, value_556, value_558, value_562, value_566], 6))
                                                            local_t2p_l419_2e543eb58d_567 = _roots.bind(_Cell(value_567))
                                                        value_569 = _roots.keep(local_t2p_l419_2e543eb58d_567)
                                                        value_570 = value_569
                                                    value_571 = _Cell(value_570)
                                                    _stmt_stack[-1].append(value_571)
                                                    value_572 = _Cell("handlePropertyResult")
                                                    _stmt_stack[-1].append(value_572)
                                                    value_573 = _Cell(True)
                                                    _stmt_stack[-1].append(value_573)
                                                    value_574 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_544, value_546, value_571, value_572, value_573)
                                                    _stmt_stack[-1].append(value_574)
                                            value_533()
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
                value_575 = local_t2p_l375_d66d67585e_13.get()
                _stmt_stack[-1].append(value_575)
                value_576 = _Cell(value_575)
                _stmt_stack[-1].append(value_576)
                value_577 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_576)
                _stmt_stack[-1].append(value_577)
                value_578 = _Cell(value_577)
                _stmt_stack[-1].append(value_578)
                value_579 = _Cell("length")
                _stmt_stack[-1].append(value_579)
                value_580 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_578, value_579)
                _stmt_stack[-1].append(value_580)
                value_581 = _Cell(value_580)
                _stmt_stack[-1].append(value_581)
                value_582 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_581)
                if value_582:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_583 = local_t2p_l370_2b87c65c33_5.get()
                                _stmt_stack[-1].append(value_583)
                                value_584 = _Cell(value_583)
                                _stmt_stack[-1].append(value_584)
                                value_585 = _Cell("issues")
                                _stmt_stack[-1].append(value_585)
                                value_586 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_584, value_585)
                                _stmt_stack[-1].append(value_586)
                                local_t2p_l420_2323411c5e_586 = value_586
                                _roots.scopes[-1].append(local_t2p_l420_2323411c5e_586)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_588 = local_t2p_l420_2323411c5e_586
                                value_589 = _Cell(value_588)
                                _stmt_stack[-1].append(value_589)
                                value_590 = "push"
                                value_591 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_590,))
                                _stmt_stack[-1].append(value_591)
                                value_592 = _Cell(value_591)
                                _stmt_stack[-1].append(value_592)
                                value_593 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_589, value_592)
                                _stmt_stack[-1].append(value_593)
                                local_t2p_l421_8683cd7679_593 = value_593
                                _roots.scopes[-1].append(local_t2p_l421_8683cd7679_593)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_595 = local_t2p_l420_2323411c5e_586
                                value_596 = _Cell(value_595)
                                _stmt_stack[-1].append(value_596)
                                value_597 = local_t2p_l421_8683cd7679_593
                                value_598 = _Cell(value_597)
                                _stmt_stack[-1].append(value_598)
                                value_599 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_596, value_598)
                                _stmt_stack[-1].append(value_599)
                                local_t2p_l422_e0d8907585_599 = value_599
                                _roots.scopes[-1].append(local_t2p_l422_e0d8907585_599)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_601 = local_t2p_l422_e0d8907585_599
                            value_602 = _Cell(value_601)
                            _stmt_stack[-1].append(value_602)
                            value_603 = local_t2p_l420_2323411c5e_586
                            value_604 = _Cell(value_603)
                            _stmt_stack[-1].append(value_604)
                            value_605 = local_t2p_l421_8683cd7679_593
                            value_606 = _Cell(value_605)
                            _stmt_stack[-1].append(value_606)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_607 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_607)
                                            local_t2p_l423_fc274b76e1_607 = value_607
                                            _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_607)
                                        with _roots.heap.statement_context:
                                            value_609 = local_t2p_l423_fc274b76e1_607
                                            value_610 = _Cell(value_609)
                                            _stmt_stack[-1].append(value_610)
                                            value_611 = _Cell("code")
                                            _stmt_stack[-1].append(value_611)
                                            value_612 = "unrecognized_keys"
                                            value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_612,))
                                            _stmt_stack[-1].append(value_613)
                                            value_614 = _Cell(value_613)
                                            _stmt_stack[-1].append(value_614)
                                            value_615 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_610, value_611, value_614)
                                        with _roots.heap.statement_context:
                                            value_616 = local_t2p_l423_fc274b76e1_607
                                            value_617 = _Cell(value_616)
                                            _stmt_stack[-1].append(value_617)
                                            value_618 = _Cell("keys")
                                            _stmt_stack[-1].append(value_618)
                                            value_619 = local_t2p_l375_d66d67585e_13.get()
                                            _stmt_stack[-1].append(value_619)
                                            value_620 = _Cell(value_619)
                                            _stmt_stack[-1].append(value_620)
                                            value_621 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_620)
                                            _stmt_stack[-1].append(value_621)
                                            value_622 = _Cell(value_621)
                                            _stmt_stack[-1].append(value_622)
                                            value_623 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_617, value_618, value_622)
                                        with _roots.heap.statement_context:
                                            value_624 = local_t2p_l423_fc274b76e1_607
                                            value_625 = _Cell(value_624)
                                            _stmt_stack[-1].append(value_625)
                                            value_626 = _Cell("input")
                                            _stmt_stack[-1].append(value_626)
                                            value_627 = local_t2p_l369_94f30f14f9_4.get()
                                            _stmt_stack[-1].append(value_627)
                                            value_628 = _Cell(value_627)
                                            _stmt_stack[-1].append(value_628)
                                            value_629 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_625, value_626, value_628)
                                        with _roots.heap.statement_context:
                                            value_630 = local_t2p_l423_fc274b76e1_607
                                            value_631 = _Cell(value_630)
                                            _stmt_stack[-1].append(value_631)
                                            value_632 = _Cell("inst")
                                            _stmt_stack[-1].append(value_632)
                                            value_633 = local_t2p_l373_fd1ef3ff75_8.get()
                                            _stmt_stack[-1].append(value_633)
                                            value_634 = _Cell(value_633)
                                            _stmt_stack[-1].append(value_634)
                                            value_635 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_631, value_632, value_634)
                                        with _roots.heap.statement_context:
                                            value_636 = local_t2p_l423_fc274b76e1_607
                                            value_637 = _Cell(value_636)
                                            _stmt_stack[-1].append(value_637)
                                            value_638 = _Cell("continue")
                                            _stmt_stack[-1].append(value_638)
                                            value_639 = True
                                            value_640 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_639,))
                                            _stmt_stack[-1].append(value_640)
                                            value_641 = _Cell(value_640)
                                            _stmt_stack[-1].append(value_641)
                                            value_642 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_637, value_638, value_641)
                                        value_643 = local_t2p_l423_fc274b76e1_607
                                        value_644 = value_643
                                    value_645 = _Cell(value_644)
                                    _stmt_stack[-1].append(value_645)
                                    value_646 = _roots.keep(_Vector([value_645], 1))
                                    local_t2p_l424_7b20a309d4_646 = _roots.bind(_Cell(value_646))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_648 = _roots.keep(local_t2p_l424_7b20a309d4_646)
                                value_649 = value_648
                            value_650 = _Cell(value_649)
                            _stmt_stack[-1].append(value_650)
                            value_651 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_602, value_604, value_606, value_650)
                            _stmt_stack[-1].append(value_651)
                            value_652 = value_651
                    except (_Return, _Thrown) as _stmt_error:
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
                value_653 = local_t2p_l368_362cc58a57_3.get()
                _stmt_stack[-1].append(value_653)
                value_654 = _Cell(value_653)
                _stmt_stack[-1].append(value_654)
                value_655 = _Cell("length")
                _stmt_stack[-1].append(value_655)
                value_656 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_654, value_655)
                _stmt_stack[-1].append(value_656)
                value_657 = _Cell(value_656)
                _stmt_stack[-1].append(value_657)
                value_658 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_657)
                value_659 = not (value_658)
                value_660 = value_659
                value_661 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_660,))
                _stmt_stack[-1].append(value_661)
                value_662 = _Cell(value_661)
                _stmt_stack[-1].append(value_662)
                value_663 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_662)
                if value_663:
                    try:
                        value_664 = local_t2p_l370_2b87c65c33_5.get()
                        _roots.operands[0].append(value_664)
                        return value_664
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_665 = _Cell("Promise")
                                _stmt_stack[-1].append(value_665)
                                value_666 = _Cell(True)
                                _stmt_stack[-1].append(value_666)
                                value_667 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_665, value_666)
                                _stmt_stack[-1].append(value_667)
                                local_t2p_l425_ecf64a3b95_667 = value_667
                                _roots.scopes[-1].append(local_t2p_l425_ecf64a3b95_667)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_669 = local_t2p_l425_ecf64a3b95_667
                                value_670 = _Cell(value_669)
                                _stmt_stack[-1].append(value_670)
                                value_671 = "all"
                                value_672 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_671,))
                                _stmt_stack[-1].append(value_672)
                                value_673 = _Cell(value_672)
                                _stmt_stack[-1].append(value_673)
                                value_674 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_670, value_673)
                                _stmt_stack[-1].append(value_674)
                                local_t2p_l426_7af04a8f4d_674 = value_674
                                _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_674)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_676 = local_t2p_l425_ecf64a3b95_667
                                value_677 = _Cell(value_676)
                                _stmt_stack[-1].append(value_677)
                                value_678 = local_t2p_l426_7af04a8f4d_674
                                value_679 = _Cell(value_678)
                                _stmt_stack[-1].append(value_679)
                                value_680 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_677, value_679)
                                _stmt_stack[-1].append(value_680)
                                local_t2p_l427_7597dba74e_680 = value_680
                                _roots.scopes[-1].append(local_t2p_l427_7597dba74e_680)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_682 = local_t2p_l427_7597dba74e_680
                            value_683 = _Cell(value_682)
                            _stmt_stack[-1].append(value_683)
                            value_684 = local_t2p_l425_ecf64a3b95_667
                            value_685 = _Cell(value_684)
                            _stmt_stack[-1].append(value_685)
                            value_686 = local_t2p_l426_7af04a8f4d_674
                            value_687 = _Cell(value_686)
                            _stmt_stack[-1].append(value_687)
                            with _roots.heap.scope_context:
                                try:
                                    value_688 = local_t2p_l368_362cc58a57_3.get()
                                    value_689 = _Cell(value_688)
                                    value_690 = _Vector([value_689], 1)
                                    local_t2p_l428_bb839307d8_690 = _roots.bind(_Cell(value_690))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_692 = _roots.keep(local_t2p_l428_bb839307d8_690)
                                value_693 = value_692
                            value_694 = _Cell(value_693)
                            _stmt_stack[-1].append(value_694)
                            value_695 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_683, value_685, value_687, value_694)
                            _stmt_stack[-1].append(value_695)
                            value_696 = value_695
                        local_t2p_l429_566fb868c4_696 = value_696
                        _roots.scopes[-1].append(local_t2p_l429_566fb868c4_696)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_698 = local_t2p_l429_566fb868c4_696
                        value_699 = _Cell(value_698)
                        _stmt_stack[-1].append(value_699)
                        value_700 = "then"
                        value_701 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_700,))
                        _stmt_stack[-1].append(value_701)
                        value_702 = _Cell(value_701)
                        _stmt_stack[-1].append(value_702)
                        value_703 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_699, value_702)
                        _stmt_stack[-1].append(value_703)
                        local_t2p_l430_688a88d892_703 = value_703
                        _roots.scopes[-1].append(local_t2p_l430_688a88d892_703)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_705 = local_t2p_l429_566fb868c4_696
                        value_706 = _Cell(value_705)
                        _stmt_stack[-1].append(value_706)
                        value_707 = local_t2p_l430_688a88d892_703
                        value_708 = _Cell(value_707)
                        _stmt_stack[-1].append(value_708)
                        value_709 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_706, value_708)
                        _stmt_stack[-1].append(value_709)
                        local_t2p_l431_a3c7a6ae7b_709 = value_709
                        _roots.scopes[-1].append(local_t2p_l431_a3c7a6ae7b_709)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_711 = local_t2p_l431_a3c7a6ae7b_709
                    value_712 = _Cell(value_711)
                    _stmt_stack[-1].append(value_712)
                    value_713 = local_t2p_l429_566fb868c4_696
                    value_714 = _Cell(value_713)
                    _stmt_stack[-1].append(value_714)
                    value_715 = local_t2p_l430_688a88d892_703
                    value_716 = _Cell(value_715)
                    _stmt_stack[-1].append(value_716)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_717 = _Cell("")
                            _stmt_stack[-1].append(value_717)
                            value_718 = _Cell(0.0)
                            _stmt_stack[-1].append(value_718)
                            value_719 = _Cell("() => {\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_719)
                            value_720 = _Cell(False)
                            _stmt_stack[-1].append(value_720)
                            value_721 = _Cell(True)
                            _stmt_stack[-1].append(value_721)
                            value_722 = local_t2p_l370_2b87c65c33_5.get()
                            _stmt_stack[-1].append(value_722)
                            value_723 = _Cell(value_722)
                            _stmt_stack[-1].append(value_723)
                            def value_724(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_a3bb58394c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_725 = capture0.get()
                                    value_726 = _storage._copy_e18b50ad06c684(value_725, True)
                                    value_727 = _Cell(value_726)
                                    return value_724(value_727)
                                return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_a3bb58394c, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_a3bb58394c), (state, capture0,))
                            value_728 = _roots.keep(value_724(value_723))
                            value_729 = _Cell(value_728)
                            _stmt_stack[-1].append(value_729)
                            value_730 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_717, value_718, value_719, value_720, value_721, value_729)
                            _stmt_stack[-1].append(value_730)
                            value_731 = _Cell(value_730)
                            _stmt_stack[-1].append(value_731)
                            value_732 = _roots.keep(_Vector([value_731], 1))
                            local_t2p_l432_a407c87dff_732 = _roots.bind(_Cell(value_732))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_734 = _roots.keep(local_t2p_l432_a407c87dff_732)
                        value_735 = value_734
                    value_736 = _Cell(value_735)
                    _stmt_stack[-1].append(value_736)
                    value_737 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_712, value_714, value_716, value_736)
                    _stmt_stack[-1].append(value_737)
                    value_738 = value_737
                _roots.operands[0].append(value_738)
                return value_738
            except (_Return, _Thrown) as _stmt_error:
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
                value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_739)
                return value_739
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_178cf0076e = False
def fn____npm_cache_packages_e149b34141797f1bdf_178cf0076e(state, local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_178cf0076e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_178cf0076e, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_178cf0076e:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_178cf0076e = True
    with state._heap.frame(state, (local_t2p_l1586_768e866e13_0, local_t2p_l1587_003c71ccc2_1, local_t2p_l1588_00f54d98b5_2, local_t2p_l1589_cb5f17c588_3, local_t2p_l1590_bf43ab69f7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1586_768e866e13_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1590_bf43ab69f7_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1587_003c71ccc2_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1588_00f54d98b5_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1590_bf43ab69f7_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1590_bf43ab69f7_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1590_bf43ab69f7_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_c4373effa3(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8fb1db9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_25c8fb1db9(state, local_t2p_l1775_97ccce7152_0, local_t2p_l1776_f2ca7f733e_1, local_t2p_l1777_47f7a2cd25_2, local_t2p_l1778_85a84d4ab1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_25c8fb1db9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8fb1db9, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8fb1db9:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_25c8fb1db9 = True
    with state._heap.frame(state, (local_t2p_l1775_97ccce7152_0, local_t2p_l1776_f2ca7f733e_1, local_t2p_l1777_47f7a2cd25_2, local_t2p_l1778_85a84d4ab1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1778_85a84d4ab1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1775_97ccce7152_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1776_f2ca7f733e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1778_85a84d4ab1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1778_85a84d4ab1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_fa0eb3ed7d(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb = False
def fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb(state, local_t2p_l1857_e754516cbe_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb, unit_267b7e6535c3, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_87edf9c4eb = True
    with state._heap.frame(state, (local_t2p_l1857_e754516cbe_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1857_e754516cbe_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("@t2:async:5667:5723:arguments")
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNewArguments_7692_a040473dd3(state, value_3, value_4)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1857_e754516cbe_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0):
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848(state, _Cell(argument0))
                    def clone():
                        return value_8()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_a76c6f7848), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_7, value_10)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_661fcc230f = False
def fn____npm_cache_packages_e149b34141797f1bdf_661fcc230f(state, local_t2p_l1912_3acad03da0_0, local_t2p_l1913_c6d270a1f2_1, local_t2p_l1914_35bf4bfbae_2, local_t2p_l1915_3f4f0d543f_3, local_t2p_l1916_6e9684e532_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_661fcc230f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_661fcc230f, unit_0fd696333616, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5bb352bec5, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_661fcc230f:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_661fcc230f = True
    with state._heap.frame(state, (local_t2p_l1912_3acad03da0_0, local_t2p_l1913_c6d270a1f2_1, local_t2p_l1914_35bf4bfbae_2, local_t2p_l1915_3f4f0d543f_3, local_t2p_l1916_6e9684e532_4,)) as _roots:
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
                        local_t2p_l1917_77e9bf6a1a_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1917_77e9bf6a1a_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l1917_77e9bf6a1a_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l1918_cd59199580_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l1918_cd59199580_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l1917_77e9bf6a1a_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l1918_cd59199580_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1919_245eb2d1b6_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1919_245eb2d1b6_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l1919_245eb2d1b6_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l1917_77e9bf6a1a_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l1918_cd59199580_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l1915_3f4f0d543f_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l1916_6e9684e532_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l1920_54b69cf605_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l1920_54b69cf605_34)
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
                        value_41 = local_t2p_l1915_3f4f0d543f_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l1921_250bb7ad7b_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l1921_250bb7ad7b_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l1922_623a4edd21_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l1922_623a4edd21_47)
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
                                    value_49 = local_t2p_l1916_6e9684e532_4.get()
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = _Cell(value_49)
                                    _stmt_stack[-1].append(value_50)
                                    value_51 = _Cell("pattern")
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                                    _stmt_stack[-1].append(value_52)
                                    local_t2p_l1923_213ce400fc_52 = value_52
                                    _roots.scopes[-1].append(local_t2p_l1923_213ce400fc_52)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_54 = local_t2p_l1923_213ce400fc_52
                                value_55 = value_54.tag
                                value_56 = value_55 == 0
                                value_57 = value_56
                                if not value_56:
                                    value_58 = local_t2p_l1923_213ce400fc_52
                                    value_59 = value_58.tag
                                    value_60 = value_59 == 1
                                    value_57 = value_60
                                if value_57:
                                    value_62 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(value_64)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = _Cell("anyString")
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_61 = value_67
                                else:
                                    value_68 = local_t2p_l1923_213ce400fc_52
                                    value_61 = value_68
                                value_69 = _roots.keep(value_61)
                            local_t2p_l1924_9bae484bcf_69 = value_69
                            _roots.scopes[-1].append(local_t2p_l1924_9bae484bcf_69)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_71 = local_t2p_l1921_250bb7ad7b_44
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = local_t2p_l1922_623a4edd21_47
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = local_t2p_l1924_9bae484bcf_69
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(True)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_72, value_74, value_76, value_77)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_79 = local_t2p_l1924_9bae484bcf_69
                        value_80 = value_79
                    value_81 = _roots.keep(value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_82 = local_t2p_l1915_3f4f0d543f_3.get()
                        _stmt_stack[-1].append(value_82)
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = _Cell("_zod")
                        _stmt_stack[-1].append(value_84)
                        value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                        _stmt_stack[-1].append(value_85)
                        local_t2p_l1925_6dd74d721f_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l1925_6dd74d721f_85)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_87 = "parse"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        local_t2p_l1926_14e96e0839_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l1926_14e96e0839_88)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_90 = _Cell("")
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(2.0)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("(payload, _) => {\n        if (def.coerce)\n            try {\n                payload.value = String(payload.value);\n            }\n            catch (_) { }\n        if (typeof payload.value === \"string\")\n            return payload;\n        payload.issues.push({\n            expected: \"string\",\n            code: \"invalid_type\",\n            input: payload.value,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(False)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(True)
                            _stmt_stack[-1].append(value_94)
                            value_95 = local_t2p_l1915_3f4f0d543f_3.get()
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l1916_6e9684e532_4.get()
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            def value_99(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_06d6468626(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_100 = capture0.get()
                                    value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                                    value_102 = _Cell(value_101)
                                    value_103 = capture1.get()
                                    value_104 = _storage._copy_e18b50ad06c684(value_103, True)
                                    value_105 = _Cell(value_104)
                                    return value_99(value_102, value_105)
                                return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_06d6468626, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_06d6468626), (state, capture0, capture1,))
                            value_106 = _roots.keep(value_99(value_96, value_98))
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_90, value_91, value_92, value_93, value_94, value_107)
                            _stmt_stack[-1].append(value_108)
                            local_t2p_l1927_99582d3672_108 = value_108
                            _roots.scopes[-1].append(local_t2p_l1927_99582d3672_108)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_110 = local_t2p_l1925_6dd74d721f_85
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l1926_14e96e0839_88
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l1927_99582d3672_108
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(True)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_111, value_113, value_115, value_116)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_118 = local_t2p_l1927_99582d3672_108
                        value_119 = value_118
                    value_120 = _roots.keep(value_119)
            except (_Return, _Thrown) as _stmt_error:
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
                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_121)
                return value_121
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6f39eaf5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f6f39eaf5(state, local_t2p_l2162_9f7c4d84a0_0, local_t2p_l2163_6d3055cabd_1, local_t2p_l2164_d42d538b08_2, local_t2p_l2165_2db45e4e8b_3, local_t2p_l2166_d0676de4a1_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f6f39eaf5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6f39eaf5, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6f39eaf5:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f6f39eaf5 = True
    with state._heap.frame(state, (local_t2p_l2162_9f7c4d84a0_0, local_t2p_l2163_6d3055cabd_1, local_t2p_l2164_d42d538b08_2, local_t2p_l2165_2db45e4e8b_3, local_t2p_l2166_d0676de4a1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2166_d0676de4a1_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2167_87c3888e67_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2167_87c3888e67_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2167_87c3888e67_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2167_87c3888e67_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2166_d0676de4a1_4.get()
                                local_t2p_l2168_ed4a0afd03_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2168_ed4a0afd03_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2169_c902aa9eac_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2169_c902aa9eac_22)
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
                                    value_28 = _Cell("cuid")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2170_7df8a7419c_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2170_7df8a7419c_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2168_ed4a0afd03_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2169_c902aa9eac_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2170_7df8a7419c_29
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
                                value_39 = local_t2p_l2170_7df8a7419c_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2167_87c3888e67_9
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
                        local_t2p_l2171_ce8cce2c40_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2171_ce8cce2c40_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2171_ce8cce2c40_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2172_eb77ed1e84_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2172_eb77ed1e84_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2171_ce8cce2c40_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2172_eb77ed1e84_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2173_c718be7f16_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2173_c718be7f16_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2173_c718be7f16_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2171_ce8cce2c40_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2172_eb77ed1e84_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2165_2db45e4e8b_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2166_d0676de4a1_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2174_e12d54565e_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2174_e12d54565e_72)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf7607846 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0cf7607846(state, local_t2p_l2534_59802df045_0, local_t2p_l2535_f6d4c1648e_1, local_t2p_l2536_8bc1e3e160_2, local_t2p_l2537_b88b4154ab_3, local_t2p_l2538_280bc3d4f9_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0cf7607846"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf7607846, unit_4d89f1d7a209, unit_571c9e1ba29a, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf7607846:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf7607846 = True
    with state._heap.frame(state, (local_t2p_l2534_59802df045_0, local_t2p_l2535_f6d4c1648e_1, local_t2p_l2536_8bc1e3e160_2, local_t2p_l2537_b88b4154ab_3, local_t2p_l2538_280bc3d4f9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2538_280bc3d4f9_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2539_daa7cef0fa_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2539_daa7cef0fa_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2539_daa7cef0fa_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2539_daa7cef0fa_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2538_280bc3d4f9_4.get()
                                local_t2p_l2540_b2f77fab54_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2540_b2f77fab54_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2541_83c3150047_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2541_83c3150047_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9d35bff559.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = _Cell("base64urlCharset")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_25, value_26)
                                    _stmt_stack[-1].append(value_27)
                                    local_t2p_l2542_315eb7567c_27 = value_27
                                    _roots.scopes[-1].append(local_t2p_l2542_315eb7567c_27)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_29 = local_t2p_l2540_b2f77fab54_19
                                    value_30 = _Cell(value_29)
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = local_t2p_l2541_83c3150047_22
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2542_315eb7567c_27
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(True)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_30, value_32, value_34, value_35)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_37 = local_t2p_l2542_315eb7567c_27
                                value_38 = value_37
                            value_39 = _roots.keep(value_38)
                        value_18 = value_39
                    else:
                        value_40 = local_t2p_l2539_daa7cef0fa_9
                        value_18 = value_40
                    value_41 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_42 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l2543_a58e259603_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l2543_a58e259603_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l2543_a58e259603_45
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = "init"
                        value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_49,))
                        _stmt_stack[-1].append(value_50)
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_48, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2544_88d7b321d3_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l2544_88d7b321d3_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_54 = local_t2p_l2543_a58e259603_45
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = local_t2p_l2544_88d7b321d3_52
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_55, value_57)
                        _stmt_stack[-1].append(value_58)
                        local_t2p_l2545_8807af011f_58 = value_58
                        _roots.scopes[-1].append(local_t2p_l2545_8807af011f_58)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_60 = local_t2p_l2545_8807af011f_58
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = local_t2p_l2543_a58e259603_45
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2544_88d7b321d3_52
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    with _roots.heap.scope_context:
                        try:
                            value_66 = local_t2p_l2537_b88b4154ab_3.get()
                            value_67 = _Cell(value_66)
                            value_68 = local_t2p_l2538_280bc3d4f9_4.get()
                            value_69 = _Cell(value_68)
                            value_70 = _Vector([value_67, value_69], 2)
                            local_t2p_l2546_dce6c42f17_70 = _roots.bind(_Cell(value_70))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = _roots.keep(local_t2p_l2546_dce6c42f17_70)
                        value_73 = value_72
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    value_75 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_61, value_63, value_65, value_74)
                    _stmt_stack[-1].append(value_75)
                    value_76 = value_75
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_77 = local_t2p_l2537_b88b4154ab_3.get()
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = _Cell("_zod")
                        _stmt_stack[-1].append(value_79)
                        value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                        _stmt_stack[-1].append(value_80)
                        local_t2p_l2547_3033cc2a87_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l2547_3033cc2a87_80)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_82 = "check"
                        value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                        local_t2p_l2548_f7114f6555_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l2548_f7114f6555_83)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_85 = _Cell("")
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(1.0)
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell("(payload) => {\n        if (isValidBase64URL(payload.value))\n            return;\n        payload.issues.push({\n            code: \"invalid_format\",\n            format: \"base64url\",\n            input: payload.value,\n            inst,\n            continue: !def.abort,\n        });\n    }")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(False)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(True)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l2537_b88b4154ab_3.get()
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l2538_280bc3d4f9_4.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            def value_94(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_95 = capture0.get()
                                    value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                                    value_97 = _Cell(value_96)
                                    value_98 = capture1.get()
                                    value_99 = _storage._copy_e18b50ad06c684(value_98, True)
                                    value_100 = _Cell(value_99)
                                    return value_94(value_97, value_100)
                                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6), (state, capture0, capture1,))
                            value_101 = _roots.keep(value_94(value_91, value_93))
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_85, value_86, value_87, value_88, value_89, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l2549_8e839331d5_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l2549_8e839331d5_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l2547_3033cc2a87_80
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l2548_f7114f6555_83
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l2549_8e839331d5_103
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
                        value_113 = local_t2p_l2549_8e839331d5_103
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_43d9148958 = False
def fn____npm_cache_packages_e149b34141797f1bdf_43d9148958(state, local_t2p_l2554_6908a723ec_0, local_t2p_l2555_01ba3e12d7_1, local_t2p_l2556_2afbeb431a_2, local_t2p_l2557_445ce459ce_3, local_t2p_l2558_a8d147778b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_43d9148958"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_43d9148958, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_43d9148958:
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_43d9148958 = True
    with state._heap.frame(state, (local_t2p_l2554_6908a723ec_0, local_t2p_l2555_01ba3e12d7_1, local_t2p_l2556_2afbeb431a_2, local_t2p_l2557_445ce459ce_3, local_t2p_l2558_a8d147778b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2558_a8d147778b_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2559_02f5992d46_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2559_02f5992d46_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2559_02f5992d46_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2559_02f5992d46_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2558_a8d147778b_4.get()
                                local_t2p_l2560_5c25be2b10_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2560_5c25be2b10_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2561_a57989ca00_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2561_a57989ca00_22)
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
                                    value_28 = _Cell("e164")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2562_38437dc815_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2562_38437dc815_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2560_5c25be2b10_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2561_a57989ca00_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2562_38437dc815_29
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
                                value_39 = local_t2p_l2562_38437dc815_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2559_02f5992d46_9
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
                        local_t2p_l2563_945700f8cb_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2563_945700f8cb_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2563_945700f8cb_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2564_b16b5e73f4_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2564_b16b5e73f4_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2563_945700f8cb_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2564_b16b5e73f4_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2565_90f0dea003_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2565_90f0dea003_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2565_90f0dea003_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2563_945700f8cb_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2564_b16b5e73f4_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2557_445ce459ce_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2558_a8d147778b_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2566_a0bd36453a_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2566_a0bd36453a_72)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7731ba2e = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c7731ba2e(state, local_t2p_l2697_70b55e7beb_0, local_t2p_l2698_3ee82b5c41_1, local_t2p_l2699_dcd247604c_2, local_t2p_l2700_963f2ce52c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c7731ba2e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7731ba2e, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7731ba2e:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7731ba2e = True
    with state._heap.frame(state, (local_t2p_l2697_70b55e7beb_0, local_t2p_l2698_3ee82b5c41_1, local_t2p_l2699_dcd247604c_2, local_t2p_l2700_963f2ce52c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2700_963f2ce52c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2697_70b55e7beb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2698_3ee82b5c41_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2700_963f2ce52c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2700_963f2ce52c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_263e18c6a4(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_94f16f7d67 = False
def fn____npm_cache_packages_e149b34141797f1bdf_94f16f7d67(state, local_t2p_l3180_387094f3e4_0, local_t2p_l3181_7b1289f2a0_1, local_t2p_l3182_aa5aa39658_2, local_t2p_l3183_acf21de5dd_3, local_t2p_l3184_c8889b45c8_4, local_t2p_l3185_a63379f993_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_94f16f7d67"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_94f16f7d67, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_94f16f7d67:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_94f16f7d67 = True
    with state._heap.frame(state, (local_t2p_l3180_387094f3e4_0, local_t2p_l3181_7b1289f2a0_1, local_t2p_l3182_aa5aa39658_2, local_t2p_l3183_acf21de5dd_3, local_t2p_l3184_c8889b45c8_4, local_t2p_l3185_a63379f993_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l3180_387094f3e4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3181_7b1289f2a0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3185_a63379f993_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3182_aa5aa39658_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3183_acf21de5dd_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3185_a63379f993_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3185_a63379f993_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_999de3d706(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_977311dce0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_977311dce0(state, local_t2p_l3318_b6e4c7e105_0, local_t2p_l3319_f8c299f28e_1, local_t2p_l3320_0f29162ea1_2, local_t2p_l3321_1313c503ec_3, local_t2p_l3322_67e6dba040_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_977311dce0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_977311dce0, unit_0cc707b6e6a3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_977311dce0:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_977311dce0 = True
    with state._heap.frame(state, (local_t2p_l3318_b6e4c7e105_0, local_t2p_l3319_f8c299f28e_1, local_t2p_l3320_0f29162ea1_2, local_t2p_l3321_1313c503ec_3, local_t2p_l3322_67e6dba040_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3318_b6e4c7e105_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3322_67e6dba040_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3319_f8c299f28e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3320_0f29162ea1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_83bacb3cde(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108(state, local_t2p_l4045_5e409b4d41_0, local_t2p_l4046_0a56d88530_1, local_t2p_l4047_ae12ab8645_2, local_t2p_l4048_38dac2b284_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a7624d108 = True
    with state._heap.frame(state, (local_t2p_l4045_5e409b4d41_0, local_t2p_l4046_0a56d88530_1, local_t2p_l4047_ae12ab8645_2, local_t2p_l4048_38dac2b284_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4048_38dac2b284_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4045_5e409b4d41_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4046_0a56d88530_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4048_38dac2b284_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_2c2610ca04(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_52e37e844c = False
def fn____npm_cache_packages_e149b34141797f1bdf_52e37e844c(state, local_t2p_l4240_45ee4ab1a3_0, local_t2p_l4241_2567d66000_1, local_t2p_l4242_5408507277_2, local_t2p_l4243_216da8f98f_3, local_t2p_l4244_6b8076311e_4, local_t2p_l4245_34010e6767_5, local_t2p_l4246_c3654b9083_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_52e37e844c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_52e37e844c, unit_232313f05355, unit_31a6101285ef, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_52e37e844c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_52e37e844c = True
    with state._heap.frame(state, (local_t2p_l4240_45ee4ab1a3_0, local_t2p_l4241_2567d66000_1, local_t2p_l4242_5408507277_2, local_t2p_l4243_216da8f98f_3, local_t2p_l4244_6b8076311e_4, local_t2p_l4245_34010e6767_5, local_t2p_l4246_c3654b9083_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:49913")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("handleExclusiveUnionResults")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(4.0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("function handleExclusiveUnionResults(results, final, inst, ctx) {\n    const matches = [];\n    for (let i = 0; i < results.length; i++) {\n        if (results[i].issues.length === 0)\n            matches.push(i);\n    }\n    if (matches.length === 1) {\n        final.value = results[matches[0]].value;\n        return final;\n    }\n    if (matches.length === 0) {\n        // No matches - same as regular union\n        final.issues.push({\n            code: \"invalid_union\",\n            input: final.value,\n            inst,\n            errors: results.map((result) => result.issues.map((iss) => util.finalizeIssue(iss, ctx, core.config()))),\n        });\n    }\n    else {\n        // Multiple matches - exclusive union failure\n        final.issues.push({\n            code: \"invalid_union\",\n            input: final.value,\n            inst,\n            errors: [],\n            inclusive: false,\n            matches,\n        });\n    }\n    return final;\n}")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_14()
                    return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_04644518fb), (state, ))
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
                        value_21 = local_t2p_l4246_c3654b9083_6.get()
                        value_22 = _Cell(value_21)
                        value_23 = local_t2p_l4241_2567d66000_1.get()
                        value_24 = _Cell(value_23)
                        value_25 = local_t2p_l4240_45ee4ab1a3_0.get()
                        value_26 = _Cell(value_25)
                        value_27 = local_t2p_l4242_5408507277_2.get()
                        value_28 = _Cell(value_27)
                        value_29 = _Vector([value_22, value_24, value_26, value_28], 4)
                        local_t2p_l4247_bf538428bc_29 = _roots.bind(_Cell(value_29))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = _roots.keep(local_t2p_l4247_bf538428bc_29)
                    value_32 = value_31
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("handleExclusiveUnionResults")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4be3605e9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_4be3605e9f(state, local_t2p_l4699_f78c92df6b_0, local_t2p_l4700_4670dfb991_1, local_t2p_l4701_bd20534bf3_2, local_t2p_l4702_a2d78a430f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4be3605e9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4be3605e9f, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4be3605e9f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4be3605e9f = True
    with state._heap.frame(state, (local_t2p_l4699_f78c92df6b_0, local_t2p_l4700_4670dfb991_1, local_t2p_l4701_bd20534bf3_2, local_t2p_l4702_a2d78a430f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4702_a2d78a430f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l4703_66d62d2c65_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l4704_45787fd018_8 = _roots.bind(_Cell(None, False))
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
                                    value_12 = local_t2p_l4703_66d62d2c65_7.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_13, value_14)
                                    _stmt_stack[-1].append(value_15)
                                    local_t2p_l4704_45787fd018_8.value = value_15
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l4705_25659c8af0_15 = _roots.bind(_Cell(value_11.value))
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
                                                                        value_22 = local_t2p_l4703_66d62d2c65_7.get()
                                                                        _stmt_stack[-1].append(value_22)
                                                                        value_23 = _Cell(value_22)
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_23)
                                                                except _Thrown as value_21:
                                                                    if value_21.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l4706_d26c4d80d5_24 = _roots.bind(_Cell(value_21.value))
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
                                                            local_t2p_l4707_7b5755b1f8_25 = _roots.bind(_Cell(value_18.value))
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
                                            value_27 = local_t2p_l4705_25659c8af0_15.get()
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
                    value_28 = local_t2p_l4704_45787fd018_8.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                local_t2p_l4708_4888775b1f_29 = value_29
                _roots.scopes[-1].append(local_t2p_l4708_4888775b1f_29)
            _stmt_stack.append([])
            try:
                value_31 = local_t2p_l4703_66d62d2c65_7.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(2.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_32, value_33)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_35 = local_t2p_l4708_4888775b1f_29
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell("l")
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_36, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l4709_03d0440eea_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l4709_03d0440eea_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l4709_03d0440eea_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                    if value_42:
                        value_44 = local_t2p_l4708_4888775b1f_29
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("r")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        value_43 = value_47
                    else:
                        value_48 = local_t2p_l4709_03d0440eea_38
                        value_43 = value_48
                    value_49 = _roots.keep(value_43)
                raise _Return(value_49)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e774a6445f = False
def fn____npm_cache_packages_e149b34141797f1bdf_e774a6445f(state, local_t2p_l5272_ab72693e83_0, local_t2p_l5273_e9a4ff7b9e_1, local_t2p_l5274_0229363fe6_2, local_t2p_l5275_c0d76c2377_3, local_t2p_l5276_a5364df75d_4, local_t2p_l5277_678277f275_5, local_t2p_l5278_658de29572_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e774a6445f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e774a6445f, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e774a6445f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e774a6445f = True
    with state._heap.frame(state, (local_t2p_l5272_ab72693e83_0, local_t2p_l5273_e9a4ff7b9e_1, local_t2p_l5274_0229363fe6_2, local_t2p_l5275_c0d76c2377_3, local_t2p_l5276_a5364df75d_4, local_t2p_l5277_678277f275_5, local_t2p_l5278_658de29572_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5272_ab72693e83_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5273_e9a4ff7b9e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5274_0229363fe6_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5278_658de29572_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5275_c0d76c2377_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5276_a5364df75d_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5278_658de29572_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5278_658de29572_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1b4ee657c4(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_551de170a2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_551de170a2(state, local_t2p_l5339_96571e3a84_0, local_t2p_l5340_7f4817c973_1, local_t2p_l5341_3ce3d297d7_2, local_t2p_l5342_f2ef910e83_3, local_t2p_l5343_cb69975c3c_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_551de170a2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_551de170a2, unit_af5bb352bec5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_551de170a2:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_551de170a2 = True
    with state._heap.frame(state, (local_t2p_l5339_96571e3a84_0, local_t2p_l5340_7f4817c973_1, local_t2p_l5341_3ce3d297d7_2, local_t2p_l5342_f2ef910e83_3, local_t2p_l5343_cb69975c3c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5339_96571e3a84_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5343_cb69975c3c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5340_7f4817c973_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5341_3ce3d297d7_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_dd25f87025(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e10aff30d = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e10aff30d(state, local_t2p_l5456_c28afe2d96_0, local_t2p_l5457_aafe951648_1, local_t2p_l5458_9b118e44c2_2, local_t2p_l5459_a217146d95_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e10aff30d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e10aff30d, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e10aff30d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e10aff30d = True
    with state._heap.frame(state, (local_t2p_l5456_c28afe2d96_0, local_t2p_l5457_aafe951648_1, local_t2p_l5458_9b118e44c2_2, local_t2p_l5459_a217146d95_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5459_a217146d95_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5456_c28afe2d96_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5457_aafe951648_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5459_a217146d95_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5459_a217146d95_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_d51355fcdc(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd = False
def fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd(state, local_t2p_l5496_e35c8e6663_0, local_t2p_l5497_c5ec469fbb_1, local_t2p_l5498_47c9a99dff_2, local_t2p_l5499_def10646fc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_28e20be3dd = True
    with state._heap.frame(state, (local_t2p_l5496_e35c8e6663_0, local_t2p_l5497_c5ec469fbb_1, local_t2p_l5498_47c9a99dff_2, local_t2p_l5499_def10646fc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5497_c5ec469fbb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5499_def10646fc_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5496_e35c8e6663_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5499_def10646fc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5499_def10646fc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_da4ae9067b(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f = False
def fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f(state, local_t2p_l5739_51adb641c6_0, local_t2p_l5740_f5dbb64aad_1, local_t2p_l5741_0337e70838_2, local_t2p_l5742_3f504e3ccd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f2c21fdc0f = True
    with state._heap.frame(state, (local_t2p_l5739_51adb641c6_0, local_t2p_l5740_f5dbb64aad_1, local_t2p_l5741_0337e70838_2, local_t2p_l5742_3f504e3ccd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5742_3f504e3ccd_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5739_51adb641c6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5740_f5dbb64aad_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5742_3f504e3ccd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_eb9deb68b4(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_42b213b149 = False
def fn____npm_cache_packages_e149b34141797f1bdf_42b213b149(state, local_t2p_l5883_9028cb13bc_0, local_t2p_l5884_8d5b4c8380_1, local_t2p_l5885_6b00ad584b_2, local_t2p_l5886_84654ab800_3, local_t2p_l5887_03a9f76394_4, local_t2p_l5888_af8015def9_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_42b213b149"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_42b213b149, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_42b213b149:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_42b213b149 = True
    with state._heap.frame(state, (local_t2p_l5883_9028cb13bc_0, local_t2p_l5884_8d5b4c8380_1, local_t2p_l5885_6b00ad584b_2, local_t2p_l5886_84654ab800_3, local_t2p_l5887_03a9f76394_4, local_t2p_l5888_af8015def9_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l5883_9028cb13bc_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5884_8d5b4c8380_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5888_af8015def9_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l5885_6b00ad584b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l5886_84654ab800_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l5888_af8015def9_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5888_af8015def9_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_50e7523def(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1(state, local_t2p_l5917_399470c916_0, local_t2p_l5918_66da9bc703_1, local_t2p_l5919_c29014e95f_2, local_t2p_l5920_6e0e355ada_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1, unit_15117e683c2d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e830be94a1 = True
    with state._heap.frame(state, (local_t2p_l5917_399470c916_0, local_t2p_l5918_66da9bc703_1, local_t2p_l5919_c29014e95f_2, local_t2p_l5920_6e0e355ada_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5920_6e0e355ada_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5917_399470c916_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5918_66da9bc703_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5920_6e0e355ada_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_9605c282e5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e9431ecfb0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e9431ecfb0(state, local_t2p_l6082_eb9dd91544_0, local_t2p_l6083_f2db121a7f_1, local_t2p_l6084_6542ec3d64_2, local_t2p_l6085_731c97c1a5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e9431ecfb0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9431ecfb0, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9431ecfb0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9431ecfb0 = True
    with state._heap.frame(state, (local_t2p_l6082_eb9dd91544_0, local_t2p_l6083_f2db121a7f_1, local_t2p_l6084_6542ec3d64_2, local_t2p_l6085_731c97c1a5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6085_731c97c1a5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5f8e1834c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5f8e1834c3(state, local_t2p_l6090_abbbc0fe55_0, local_t2p_l6091_5e83206db4_1, local_t2p_l6092_e282043a72_2, local_t2p_l6093_ac2795d0bb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5f8e1834c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f8e1834c3, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f8e1834c3:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5f8e1834c3 = True
    with state._heap.frame(state, (local_t2p_l6090_abbbc0fe55_0, local_t2p_l6091_5e83206db4_1, local_t2p_l6092_e282043a72_2, local_t2p_l6093_ac2795d0bb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("pattern")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l6094_7567dd8217_7 = value_7
                _roots.scopes[-1].append(local_t2p_l6094_7567dd8217_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l6094_7567dd8217_7
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6093_ac2795d0bb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("def")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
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
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("pattern")
                _stmt_stack[-1].append(value_22)
                value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = local_t2p_l6094_7567dd8217_7
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_29)
                if value_30:
                    value_32 = _Cell("RegExp")
                    _stmt_stack[-1].append(value_32)
                    value_33 = _Cell(True)
                    _stmt_stack[-1].append(value_33)
                    value_34 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_32, value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = "^("
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_39 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_40)
                                    _stmt_stack[-1].append(value_41)
                                    local_t2p_l6095_d50eb45877_41 = value_41
                                    _roots.scopes[-1].append(local_t2p_l6095_d50eb45877_41)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l6095_d50eb45877_41
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = "cleanRegex"
                                    value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_45,))
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_44, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l6096_609bb63cac_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l6096_609bb63cac_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_50 = local_t2p_l6095_d50eb45877_41
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l6096_609bb63cac_48
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_51, value_53)
                                    _stmt_stack[-1].append(value_54)
                                    local_t2p_l6097_ca53349082_54 = value_54
                                    _roots.scopes[-1].append(local_t2p_l6097_ca53349082_54)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_56 = local_t2p_l6097_ca53349082_54
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = local_t2p_l6095_d50eb45877_41
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l6096_609bb63cac_48
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_62 = local_t2p_l6094_7567dd8217_7
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = _Cell("source")
                                        _stmt_stack[-1].append(value_66)
                                        value_67 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_65, value_66)
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = _roots.keep(_Vector([value_68], 1))
                                        local_t2p_l6098_3712792727_69 = _roots.bind(_Cell(value_69))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_71 = _roots.keep(local_t2p_l6098_3712792727_69)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_57, value_59, value_61, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = value_74
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = "|null)$"
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _roots.keep(_Vector([value_85], 1))
                            local_t2p_l6099_575e49f4e9_86 = _roots.bind(_Cell(value_86))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = _roots.keep(local_t2p_l6099_575e49f4e9_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_35, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_31 = value_91
                else:
                    value_92 = _Cell("undefined")
                    _stmt_stack[-1].append(value_92)
                    value_93 = _Cell(True)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_92, value_93)
                    _stmt_stack[-1].append(value_94)
                    value_31 = value_94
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
            try:
                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_95)
                return value_95
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3(state, local_t2p_l6110_4d36935e90_0, local_t2p_l6111_7005512955_1, local_t2p_l6112_6a415bfeb4_2, local_t2p_l6113_a071f93d37_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8df6bd37e3 = True
    with state._heap.frame(state, (local_t2p_l6110_4d36935e90_0, local_t2p_l6111_7005512955_1, local_t2p_l6112_6a415bfeb4_2, local_t2p_l6113_a071f93d37_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6113_a071f93d37_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6110_4d36935e90_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6111_7005512955_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6113_a071f93d37_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_b3c58f8d84(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b2bbd9d71b = False
def fn____npm_cache_packages_e149b34141797f1bdf_b2bbd9d71b(state, local_t2p_l6173_d6c3a72da5_0, local_t2p_l6174_67ea602436_1, local_t2p_l6175_dbdda8ecfe_2, local_t2p_l6176_b12b6980a5_3, local_t2p_l6177_6cb3d8d440_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b2bbd9d71b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2bbd9d71b, unit_232313f05355, unit_8bbb157562b1, unit_af5bb352bec5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2bbd9d71b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b2bbd9d71b = True
    with state._heap.frame(state, (local_t2p_l6173_d6c3a72da5_0, local_t2p_l6174_67ea602436_1, local_t2p_l6175_dbdda8ecfe_2, local_t2p_l6176_b12b6980a5_3, local_t2p_l6177_6cb3d8d440_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:88001")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("handleDefaultResult")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function handleDefaultResult(payload, def) {\n    if (payload.value === undefined) {\n        payload.value = def.defaultValue;\n    }\n    return payload;\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_39251b8eba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_39251b8eba, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_39251b8eba), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_6, value_7, value_8, value_9, value_10, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    try:
                        value_19 = local_t2p_l6177_6cb3d8d440_4.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l6173_d6c3a72da5_0.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l6178_ae8a41a5e0_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l6178_ae8a41a5e0_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("handleDefaultResult")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(True)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_16, value_18, value_27, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2b54da295f = False
def fn____npm_cache_packages_e149b34141797f1bdf_2b54da295f(state, local_t2p_l6406_97d3c15d78_0, local_t2p_l6407_eb865fe1e5_1, local_t2p_l6408_f06e313bcf_2, local_t2p_l6409_2449cbb814_3, local_t2p_l6410_539d149342_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b54da295f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b54da295f, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b54da295f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2b54da295f = True
    with state._heap.frame(state, (local_t2p_l6406_97d3c15d78_0, local_t2p_l6407_eb865fe1e5_1, local_t2p_l6408_f06e313bcf_2, local_t2p_l6409_2449cbb814_3, local_t2p_l6410_539d149342_4,)) as _roots:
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
                        local_t2p_l6411_cef7b3cde4_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l6411_cef7b3cde4_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l6411_cef7b3cde4_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l6412_84099ccb17_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l6412_84099ccb17_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l6411_cef7b3cde4_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l6412_84099ccb17_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l6413_823b2a097c_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l6413_823b2a097c_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l6413_823b2a097c_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l6411_cef7b3cde4_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l6412_84099ccb17_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l6409_2449cbb814_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l6410_539d149342_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l6414_64284d0821_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l6414_64284d0821_34)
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
                        value_41 = local_t2p_l6409_2449cbb814_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l6415_705a115dac_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l6415_705a115dac_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l6416_aebafea8c6_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l6416_aebafea8c6_47)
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
                            value_51 = _Cell("(payload, ctx) => {\n        if (ctx.direction === \"backward\") {\n            throw new core.$ZodEncodeError(\"ZodSuccess\");\n        }\n        const result = def.innerType._zod.run(payload, ctx);\n        if (result instanceof Promise) {\n            return result.then((result) => {\n                payload.value = result.issues.length === 0;\n                return payload;\n            });\n        }\n        payload.value = result.issues.length === 0;\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l6410_539d149342_4.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            def value_56(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_57 = capture0.get()
                                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                    value_59 = _Cell(value_58)
                                    return value_56(value_59)
                                return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_ef0d3445dd), (state, capture0,))
                            value_60 = _roots.keep(value_56(value_55))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l6417_346c26da05_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l6417_346c26da05_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l6415_705a115dac_44
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l6416_aebafea8c6_47
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l6417_346c26da05_62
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
                        value_72 = local_t2p_l6417_346c26da05_62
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7076351f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7076351f5(state, local_t2p_l7154_1ded42d1b1_0, local_t2p_l7155_01e396395e_1, local_t2p_l7156_8dd8acf1ec_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7076351f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7076351f5, unit_a28d0c353178, unit_af5bb352bec5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7076351f5:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7076351f5 = True
    with state._heap.frame(state, (local_t2p_l7154_1ded42d1b1_0, local_t2p_l7155_01e396395e_1, local_t2p_l7156_8dd8acf1ec_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7156_8dd8acf1ec_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7156_8dd8acf1ec_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7154_1ded42d1b1_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7155_01e396395e_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_b5fb05047d(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                        value_20 = _Cell(value_19)
                        return value_14(value_17, value_20)
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_b5fb05047d, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_b5fb05047d), (state, capture0, capture1,))
                value_21 = _roots.keep(value_14(value_11, value_13))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21(state, local_t2p_l7173_bb697a05f7_0, local_t2p_l7174_e547716525_1, local_t2p_l7175_4c7889a222_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21, unit_a28d0c353178, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21 = True
    with state._heap.frame(state, (local_t2p_l7173_bb697a05f7_0, local_t2p_l7174_e547716525_1, local_t2p_l7175_4c7889a222_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7175_4c7889a222_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7175_4c7889a222_2.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l7173_bb697a05f7_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l7174_e547716525_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                def value_14(capture0, capture1):
                    def invoke(argument2):
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_73aa055e18(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_15 = capture0.get()
                        value_16 = _storage._copy_e18b50ad06c684(value_15, True)
                        value_17 = _Cell(value_16)
                        value_18 = capture1.get()
                        value_19 = _storage._copy_e18b50ad06c684(value_18, True)
                        value_20 = _Cell(value_19)
                        return value_14(value_17, value_20)
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_73aa055e18, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_73aa055e18), (state, capture0, capture1,))
                value_21 = _roots.keep(value_14(value_11, value_13))
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncAwait_22052____83b990f849(state, value_5, value_9, value_22)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_846816e51c = False
def fn____npm_cache_packages_e149b34141797f1bdf_846816e51c(state, local_t2p_l7176_e7e562490e_0, local_t2p_l7177_0cf7303260_1, local_t2p_l7178_d582877f36_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_846816e51c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_846816e51c, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_846816e51c:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_846816e51c = True
    with state._heap.frame(state, (local_t2p_l7176_e7e562490e_0, local_t2p_l7177_0cf7303260_1, local_t2p_l7178_d582877f36_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7178_d582877f36_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(True)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l7179_c9787ce4df_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l7179_c9787ce4df_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l7179_c9787ce4df_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "apply"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l7180_4011bd3b6d_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l7180_4011bd3b6d_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l7179_c9787ce4df_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l7180_4011bd3b6d_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l7181_5af05d8c0f_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l7181_5af05d8c0f_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l7181_5af05d8c0f_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l7179_c9787ce4df_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l7180_4011bd3b6d_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l7177_0cf7303260_1.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = local_t2p_l7178_d582877f36_2.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l7178_d582877f36_2.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell("parsedArgs_103028")
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_36, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _roots.keep(_Vector([value_30, value_34, value_39], 3))
                            local_t2p_l7182_103c2a0a7b_40 = _roots.bind(_Cell(value_40))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_42 = _roots.keep(local_t2p_l7182_103c2a0a7b_40)
                        value_43 = value_42
                    value_44 = _Cell(value_43)
                    _stmt_stack[-1].append(value_44)
                    value_45 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l7178_d582877f36_2.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = local_t2p_l7176_e7e562490e_0.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = local_t2p_l7177_0cf7303260_1.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                def value_55(capture0, capture1):
                    def invoke(argument2):
                        return fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_56 = capture0.get()
                        value_57 = _storage._copy_e18b50ad06c684(value_56, True)
                        value_58 = _Cell(value_57)
                        value_59 = capture1.get()
                        value_60 = _storage._copy_e18b50ad06c684(value_59, True)
                        value_61 = _Cell(value_60)
                        return value_55(value_58, value_61)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_36c166ce21), (state, capture0, capture1,))
                value_62 = _roots.keep(value_55(value_52, value_54))
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_50, value_63)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54 = False
def fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54(state, local_t2p_l7411_2298fea973_0, local_t2p_l7412_ddaf004fae_1, local_t2p_l7413_1e875cf539_2, local_t2p_l7414_7590c5a8cb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54, unit_31bab27ef392, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_812d07fb54 = True
    with state._heap.frame(state, (local_t2p_l7411_2298fea973_0, local_t2p_l7412_ddaf004fae_1, local_t2p_l7413_1e875cf539_2, local_t2p_l7414_7590c5a8cb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7414_7590c5a8cb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7411_2298fea973_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7412_ddaf004fae_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7414_7590c5a8cb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e30dcbd76b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1(state, local_t2p_l7432_a56e7a9b5b_0, local_t2p_l7433_5aa108a595_1, local_t2p_l7434_3d0ab28833_2, local_t2p_l7435_58ef11b6d9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1, unit_15117e683c2d, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a3637356d1 = True
    with state._heap.frame(state, (local_t2p_l7432_a56e7a9b5b_0, local_t2p_l7433_5aa108a595_1, local_t2p_l7434_3d0ab28833_2, local_t2p_l7435_58ef11b6d9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7435_58ef11b6d9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7432_a56e7a9b5b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7433_5aa108a595_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7435_58ef11b6d9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_d33a6009cc(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9989787468 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9989787468(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9989787468"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9989787468, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9989787468:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9989787468 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_88b9545341.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c71903a7ff = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55c9802f24 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_10b5cf83ad.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2c29cea3c2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_41ba60fe37.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a = False
def fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ee833306a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c42cfde10e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1460ba654e = False
def fn____npm_cache_packages_e149b34141797f1bdf_1460ba654e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1460ba654e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1460ba654e, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1460ba654e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1460ba654e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCUID")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1899710973 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1899710973(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1899710973"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1899710973, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1899710973:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1899710973 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodISODateTime")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1478a6b58c = False
def fn____npm_cache_packages_e149b34141797f1bdf_1478a6b58c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1478a6b58c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1478a6b58c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1478a6b58c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1478a6b58c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodBase64")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_64f8d20c6a = False
def fn____npm_cache_packages_e149b34141797f1bdf_64f8d20c6a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_64f8d20c6a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_64f8d20c6a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_64f8d20c6a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_64f8d20c6a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodBase64URL")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_92d968ab0c = False
def fn____npm_cache_packages_e149b34141797f1bdf_92d968ab0c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_92d968ab0c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_92d968ab0c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_92d968ab0c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_92d968ab0c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodEnum")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d1e1d0a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8d1e1d0a6(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8d1e1d0a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d1e1d0a6, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d1e1d0a6:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8d1e1d0a6 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodCodec")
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
