# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, local_t2p_l420_2323411c5e_3, local_t2p_l421_8683cd7679_4, local_t2p_l422_e0d8907585_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_396d7db8f2 = True
    with state._heap.frame(state, (local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1, local_t2p_l419_2e543eb58d_2, local_t2p_l420_2323411c5e_3, local_t2p_l421_8683cd7679_4, local_t2p_l422_e0d8907585_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("cl")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l423_fc274b76e1_9 = value_9
                _roots.scopes[-1].append(local_t2p_l423_fc274b76e1_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l423_fc274b76e1_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l420_2323411c5e_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("_zod")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("constr")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_21 = local_t2p_l421_8683cd7679_4.get()
                                local_t2p_l424_7b20a309d4_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l424_7b20a309d4_21)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_23 = local_t2p_l424_7b20a309d4_21
                            value_24 = value_23.tag
                            value_25 = value_24 == 0
                            value_26 = value_25
                            if not value_25:
                                value_27 = local_t2p_l424_7b20a309d4_21
                                value_28 = value_27.tag
                                value_29 = value_28 == 1
                                value_26 = value_29
                            if value_26:
                                value_31 = local_t2p_l420_2323411c5e_3.get()
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = _Cell("_zod")
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_32, value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell("def")
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                value_30 = value_37
                            else:
                                value_38 = local_t2p_l424_7b20a309d4_21
                                value_30 = value_38
                            value_39 = _roots.keep(value_30)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _roots.keep(_Vector([value_40], 1))
                        local_t2p_l425_ecf64a3b95_41 = _roots.bind(_Cell(value_41))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_43 = _roots.keep(local_t2p_l425_ecf64a3b95_41)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_20, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_49 = local_t2p_l421_8683cd7679_4.get()
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                        value_52 = not (value_51)
                        value_53 = value_52
                        value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_53,))
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l426_7af04a8f4d_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l426_7af04a8f4d_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_56 = local_t2p_l426_7af04a8f4d_54
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_57)
                    if value_58:
                        value_60 = local_t2p_l426_7af04a8f4d_54
                        value_59 = value_60
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_61 = local_t2p_l422_e0d8907585_5.get()
                                local_t2p_l427_7597dba74e_61 = value_61
                                _roots.scopes[-1].append(local_t2p_l427_7597dba74e_61)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_63 = local_t2p_l427_7597dba74e_61
                            value_64 = value_63.tag
                            value_65 = value_64 == 0
                            value_66 = value_65
                            if not value_65:
                                value_67 = local_t2p_l427_7597dba74e_61
                                value_68 = value_67.tag
                                value_69 = value_68 == 1
                                value_66 = value_69
                            if value_66:
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_71)
                                value_70 = value_71
                            else:
                                value_72 = local_t2p_l427_7597dba74e_61
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell("parent")
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                _stmt_stack[-1].append(value_75)
                                value_70 = value_75
                            value_76 = _roots.keep(value_70)
                        value_59 = value_76
                    value_77 = _roots.keep(value_59)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_78)
                if value_79:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l423_fc274b76e1_9
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell("_zod")
                                _stmt_stack[-1].append(value_84)
                                value_85 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_83, value_84)
                                _stmt_stack[-1].append(value_85)
                                local_t2p_l428_bb839307d8_85 = value_85
                                _roots.scopes[-1].append(local_t2p_l428_bb839307d8_85)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_87 = "parent"
                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                local_t2p_l429_566fb868c4_88 = value_88
                                _roots.scopes[-1].append(local_t2p_l429_566fb868c4_88)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                try:
                                    value_90 = local_t2p_l420_2323411c5e_3.get()
                                    local_t2p_l430_688a88d892_90 = value_90
                                    _roots.scopes[-1].append(local_t2p_l430_688a88d892_90)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_92 = local_t2p_l428_bb839307d8_85
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l429_566fb868c4_88
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = local_t2p_l430_688a88d892_90
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(True)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_93, value_95, value_97, value_98)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_100 = local_t2p_l430_688a88d892_90
                                value_101 = value_100
                            value_102 = _roots.keep(value_101)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l423_fc274b76e1_9
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d = False
def fn____npm_cache_packages_e149b34141797f1bdf_16931e639d(state, local_t2p_l1012_d9641f60b9_0, local_t2p_l1013_78f7c393d1_1, local_t2p_l1014_c613cca9a6_2, local_t2p_l1015_0e45ce844a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_16931e639d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d, unit_232313f05355, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d:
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
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_16931e639d = True
    with state._heap.frame(state, (local_t2p_l1012_d9641f60b9_0, local_t2p_l1013_78f7c393d1_1, local_t2p_l1014_c613cca9a6_2, local_t2p_l1015_0e45ce844a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("cleanHex")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l1016_c31e294762_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("bytes")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l1017_9476119c8e_11 = value_11
                _roots.scopes[-1].append(local_t2p_l1017_9476119c8e_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1016_c31e294762_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = local_t2p_l1015_0e45ce844a_3.get()
                        local_t2p_l1018_14cb2ba68c_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l1018_14cb2ba68c_15)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l1018_14cb2ba68c_15
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = "replace"
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_18, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l1019_ac9ed1027f_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l1019_ac9ed1027f_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l1018_14cb2ba68c_15
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = local_t2p_l1019_ac9ed1027f_22
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_25, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l1020_1030a3f7bd_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l1020_1030a3f7bd_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_30 = local_t2p_l1020_1030a3f7bd_28
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l1018_14cb2ba68c_15
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    value_34 = local_t2p_l1019_ac9ed1027f_22
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_36 = _Cell("/^0x/")
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = ""
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_38, value_41], 2))
                            local_t2p_l1021_4bcb4f8976_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l1021_4bcb4f8976_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_31, value_33, value_35, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_49)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_51 = local_t2p_l1016_c31e294762_7.get()
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell("length")
                _stmt_stack[-1].append(value_55)
                value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = 2.0
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_58,))
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsRemainder_367313____e39256b185(state, value_57, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = 0.0
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_62, value_65)
                value_67 = not (value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = _Cell("Error")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(True)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = "Invalid hex string length"
                                value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                value_78 = _Cell(value_77)
                                value_79 = _Vector([value_78], 1)
                                local_t2p_l1022_a0269abee9_79 = _roots.bind(_Cell(value_79))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_81 = _roots.keep(local_t2p_l1022_a0269abee9_79)
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_75, value_83)
                        _stmt_stack[-1].append(value_84)
                        raise _Thrown("_exception_e18b50ad06c684", value_84, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l1017_9476119c8e_11
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell("Uint8Array")
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(True)
                _stmt_stack[-1].append(value_88)
                value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_87, value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l1016_c31e294762_7.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell("length")
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_94, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = 2.0
                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_98,))
                        _stmt_stack[-1].append(value_99)
                        value_100 = _Cell(value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_97, value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell(value_101)
                        _stmt_stack[-1].append(value_102)
                        value_103 = _roots.keep(_Vector([value_102], 1))
                        local_t2p_l1023_c295018892_103 = _roots.bind(_Cell(value_103))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_105 = _roots.keep(local_t2p_l1023_c295018892_103)
                    value_106 = value_105
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_90, value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(value_108)
                _stmt_stack[-1].append(value_109)
                value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_86, value_109)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_111 = _Cell("i")
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(True)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_111, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l1024_b77f686448_113 = _roots.bind(_Cell(value_113))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l1024_b77f686448_113.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = 0.0
                        value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_117,))
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_116, value_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l1024_b77f686448_113.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l1024_b77f686448_113.value = value_123
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_124 = local_t2p_l1024_b77f686448_113.get()
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = local_t2p_l1016_c31e294762_7.get()
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell(value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell(value_130)
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell("length")
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_131, value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("Lt")
                                _stmt_stack[-1].append(value_135)
                                value_136 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_127, value_134, value_135)
                                value_137 = value_136
                                value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_137,))
                                _stmt_stack[-1].append(value_138)
                                value_139 = _Cell(value_138)
                                _stmt_stack[-1].append(value_139)
                                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_139)
                                value_141 = value_140
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_141:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_142 = local_t2p_l1017_9476119c8e_11
                                            value_143 = _Cell(value_142)
                                            _stmt_stack[-1].append(value_143)
                                            value_144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_143)
                                            _stmt_stack[-1].append(value_144)
                                            local_t2p_l1025_d9659c70bd_144 = _roots.bind(_Cell(value_144))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_146 = local_t2p_l1024_b77f686448_113.get()
                                            _stmt_stack[-1].append(value_146)
                                            value_147 = _Cell(value_146)
                                            _stmt_stack[-1].append(value_147)
                                            value_148 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_147)
                                            _stmt_stack[-1].append(value_148)
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = 2.0
                                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_150,))
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_149, value_152)
                                            _stmt_stack[-1].append(value_153)
                                            local_t2p_l1026_e9986fd524_153 = _roots.bind(_Cell(value_153))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_155():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_156 = _Cell("Number")
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = _Cell(True)
                                                            _stmt_stack[-1].append(value_157)
                                                            value_158 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_156, value_157)
                                                            _stmt_stack[-1].append(value_158)
                                                            local_t2p_l1027_13f322c0dc_158 = value_158
                                                            _roots.scopes[-1].append(local_t2p_l1027_13f322c0dc_158)
                                                        with _roots.heap.statement_context:
                                                            value_160 = local_t2p_l1027_13f322c0dc_158
                                                            value_161 = _Cell(value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = "parseInt"
                                                            value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = _Cell(value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_161, value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            local_t2p_l1028_479a90378c_165 = value_165
                                                            _roots.scopes[-1].append(local_t2p_l1028_479a90378c_165)
                                                        with _roots.heap.statement_context:
                                                            value_167 = local_t2p_l1027_13f322c0dc_158
                                                            value_168 = _Cell(value_167)
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = local_t2p_l1028_479a90378c_165
                                                            value_170 = _Cell(value_169)
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_168, value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            local_t2p_l1029_2426763fb3_171 = value_171
                                                            _roots.scopes[-1].append(local_t2p_l1029_2426763fb3_171)
                                                        value_173 = local_t2p_l1029_2426763fb3_171
                                                        value_174 = _Cell(value_173)
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = local_t2p_l1027_13f322c0dc_158
                                                        value_176 = _Cell(value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = local_t2p_l1028_479a90378c_165
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_179 = local_t2p_l1016_c31e294762_7.get()
                                                                        _stmt_stack[-1].append(value_179)
                                                                        value_180 = _Cell(value_179)
                                                                        _stmt_stack[-1].append(value_180)
                                                                        value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                                                                        _stmt_stack[-1].append(value_181)
                                                                        local_t2p_l1030_27ce635381_181 = value_181
                                                                        _roots.scopes[-1].append(local_t2p_l1030_27ce635381_181)
                                                                    with _roots.heap.statement_context:
                                                                        value_183 = local_t2p_l1030_27ce635381_181
                                                                        value_184 = _Cell(value_183)
                                                                        _stmt_stack[-1].append(value_184)
                                                                        value_185 = "slice"
                                                                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                                                                        _stmt_stack[-1].append(value_186)
                                                                        value_187 = _Cell(value_186)
                                                                        _stmt_stack[-1].append(value_187)
                                                                        value_188 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_184, value_187)
                                                                        _stmt_stack[-1].append(value_188)
                                                                        local_t2p_l1031_6529ea265b_188 = value_188
                                                                        _roots.scopes[-1].append(local_t2p_l1031_6529ea265b_188)
                                                                    with _roots.heap.statement_context:
                                                                        value_190 = local_t2p_l1030_27ce635381_181
                                                                        value_191 = _Cell(value_190)
                                                                        _stmt_stack[-1].append(value_191)
                                                                        value_192 = local_t2p_l1031_6529ea265b_188
                                                                        value_193 = _Cell(value_192)
                                                                        _stmt_stack[-1].append(value_193)
                                                                        value_194 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_191, value_193)
                                                                        _stmt_stack[-1].append(value_194)
                                                                        local_t2p_l1032_ef2c76b35d_194 = value_194
                                                                        _roots.scopes[-1].append(local_t2p_l1032_ef2c76b35d_194)
                                                                    value_196 = local_t2p_l1032_ef2c76b35d_194
                                                                    value_197 = _Cell(value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = local_t2p_l1030_27ce635381_181
                                                                    value_199 = _Cell(value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = local_t2p_l1031_6529ea265b_188
                                                                    value_201 = _Cell(value_200)
                                                                    _stmt_stack[-1].append(value_201)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_202 = local_t2p_l1024_b77f686448_113.get()
                                                                            _stmt_stack[-1].append(value_202)
                                                                            value_203 = _Cell(value_202)
                                                                            _stmt_stack[-1].append(value_203)
                                                                            value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                                                            _stmt_stack[-1].append(value_204)
                                                                            value_205 = _Cell(value_204)
                                                                            _stmt_stack[-1].append(value_205)
                                                                            value_206 = local_t2p_l1024_b77f686448_113.get()
                                                                            _stmt_stack[-1].append(value_206)
                                                                            value_207 = _Cell(value_206)
                                                                            _stmt_stack[-1].append(value_207)
                                                                            value_208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_207)
                                                                            _stmt_stack[-1].append(value_208)
                                                                            value_209 = _Cell(value_208)
                                                                            _stmt_stack[-1].append(value_209)
                                                                            value_210 = 2.0
                                                                            value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_210,))
                                                                            _stmt_stack[-1].append(value_211)
                                                                            value_212 = _Cell(value_211)
                                                                            _stmt_stack[-1].append(value_212)
                                                                            value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_209, value_212)
                                                                            _stmt_stack[-1].append(value_213)
                                                                            value_214 = _Cell(value_213)
                                                                            _stmt_stack[-1].append(value_214)
                                                                            value_215 = _roots.keep(_Vector([value_205, value_214], 2))
                                                                            local_t2p_l1033_2226c52d3e_215 = _roots.bind(_Cell(value_215))
                                                                        value_217 = _roots.keep(local_t2p_l1033_2226c52d3e_215)
                                                                        value_218 = value_217
                                                                    value_219 = _Cell(value_218)
                                                                    _stmt_stack[-1].append(value_219)
                                                                    value_220 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_197, value_199, value_201, value_219)
                                                                    _stmt_stack[-1].append(value_220)
                                                                    value_221 = value_220
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = 16.0
                                                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_223,))
                                                                _stmt_stack[-1].append(value_224)
                                                                value_225 = _Cell(value_224)
                                                                _stmt_stack[-1].append(value_225)
                                                                value_226 = _roots.keep(_Vector([value_222, value_225], 2))
                                                                local_t2p_l1034_89709077ed_226 = _roots.bind(_Cell(value_226))
                                                            value_228 = _roots.keep(local_t2p_l1034_89709077ed_226)
                                                            value_229 = value_228
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_174, value_176, value_178, value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = value_231
                                                    local_t2p_l1035_96afe2a29e_232 = value_232
                                                    _roots.scopes[-1].append(local_t2p_l1035_96afe2a29e_232)
                                                _stmt_stack.append([])
                                                try:
                                                    value_234 = local_t2p_l1025_d9659c70bd_144.get()
                                                    _stmt_stack[-1].append(value_234)
                                                    value_235 = _Cell(value_234)
                                                    _stmt_stack[-1].append(value_235)
                                                    value_236 = local_t2p_l1026_e9986fd524_153.get()
                                                    _stmt_stack[-1].append(value_236)
                                                    value_237 = _Cell(value_236)
                                                    _stmt_stack[-1].append(value_237)
                                                    value_238 = local_t2p_l1035_96afe2a29e_232
                                                    value_239 = _Cell(value_238)
                                                    _stmt_stack[-1].append(value_239)
                                                    value_240 = _Cell(True)
                                                    _stmt_stack[-1].append(value_240)
                                                    value_241 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_235, value_237, value_239, value_240)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_242 = local_t2p_l1035_96afe2a29e_232
                                                value_243 = value_242
                                            return value_243
                                        value_244 = _roots.keep(value_155())
                                        value_245 = value_244
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_246 = local_t2p_l1024_b77f686448_113.get()
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = _Cell(value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_247)
                                    _stmt_stack[-1].append(value_248)
                                    local_t2p_l1024_b77f686448_113.value = value_248
                                except (_Return, _Thrown) as _stmt_error:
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
                                        def value_249():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_250 = local_t2p_l1024_b77f686448_113.get()
                                                    _stmt_stack[-1].append(value_250)
                                                    value_251 = _Cell(value_250)
                                                    _stmt_stack[-1].append(value_251)
                                                    value_252 = _Cell("i")
                                                    _stmt_stack[-1].append(value_252)
                                                    value_253 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_251, value_252)
                                                    _stmt_stack[-1].append(value_253)
                                                    local_t2p_l1036_fc230e2556_253 = value_253
                                                    _roots.scopes[-1].append(local_t2p_l1036_fc230e2556_253)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    with _roots.heap.statement_context:
                                                        value_255 = local_t2p_l1036_fc230e2556_253
                                                        value_256 = _Cell(value_255)
                                                        _stmt_stack[-1].append(value_256)
                                                        value_257 = 2.0
                                                        value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_257,))
                                                        _stmt_stack[-1].append(value_258)
                                                        value_259 = _Cell(value_258)
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_256, value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        local_t2p_l1037_810c09e7d3_260 = value_260
                                                        _roots.scopes[-1].append(local_t2p_l1037_810c09e7d3_260)
                                                    with _roots.heap.statement_context:
                                                        value_262 = local_t2p_l1024_b77f686448_113.get()
                                                        _stmt_stack[-1].append(value_262)
                                                        value_263 = _Cell(value_262)
                                                        _stmt_stack[-1].append(value_263)
                                                        value_264 = local_t2p_l1037_810c09e7d3_260
                                                        value_265 = _Cell(value_264)
                                                        _stmt_stack[-1].append(value_265)
                                                        value_266 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_263, value_265)
                                                    value_267 = local_t2p_l1037_810c09e7d3_260
                                                    value_268 = value_267
                                                value_269 = _roots.keep(value_268)
                                            return value_269
                                        value_270 = _roots.keep(value_249())
                                        value_271 = value_270
                            except _Continue:
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_272 = local_t2p_l1017_9476119c8e_11
                value_273 = _Cell(value_272)
                _stmt_stack[-1].append(value_273)
                value_274 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_273)
                _stmt_stack[-1].append(value_274)
                raise _Return(value_274)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_275)
                raise _Return(value_275)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc = False
def fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc, unit_232313f05355, unit_27fa1200fdb8, unit_377699ecef4b, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_62b9d80a1bba, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_8fb20d2375d2, unit_961bc577af81, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a6ebd21cccb4, unit_a87369164ae0, unit_ac73ed8aef22, unit_ad57b99a2732, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eff2fff6b687, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_1 as unit_8fb20d2375d2
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_5 as unit_ad57b99a2732
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_8 as unit_eff2fff6b687
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1f113c5dcc = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_64bb8b1048.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = _Cell("Cached")
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(False)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_3, value_4)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l1170_35fe6f9258_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1170_35fe6f9258_5)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_7 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l1171_ea6239606a_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l1171_ea6239606a_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = _Cell("Cached")
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l1170_35fe6f9258_5
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c, invoke, clone, state._function_code(unit_8fb20d2375d2.fn____npm_cache_packages_e149b34141797f1bdf_ffa168037c), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l1171_ea6239606a_7
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_9, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l1172_1d2f792765_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l1172_1d2f792765_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l1172_1d2f792765_19
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("prototype")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l1173_1088a66643_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l1173_1088a66643_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l1173_1088a66643_24
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell("value")
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell("")
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l1170_35fe6f9258_5
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        def value_32(capture0):
                            def invoke(argument1, argument2):
                                return unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_9939512faf(state, capture0, _Cell(argument1), _Cell(argument2))
                            def clone():
                                value_33 = capture0.get()
                                value_34 = _Cell(value_33)
                                return value_32(value_34)
                            return _Function(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_9939512faf, invoke, clone, state._function_code(unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_9939512faf), (state, capture0,))
                        value_35 = _roots.keep(value_32(value_31))
                        value_36 = _Cell(value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsFunctionNew_68380____cd0d5062a4(state, value_29, value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = _Cell(False)
                        _stmt_stack[-1].append(value_41)
                        value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsDefineAccessor_37147____d595bd9f95(state, value_27, value_28, value_38, value_40, value_41)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_43 = local_t2p_l1170_35fe6f9258_5
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = local_t2p_l1172_1d2f792765_19
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = local_t2p_l1172_1d2f792765_19
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = state.global____npm_cache_packages_e149b34141797f1bdf_d251c82728.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("Symbol")
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(True)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_54, value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                with _roots.heap.scope_context:
                    try:
                        value_60 = "evaluating"
                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                        value_62 = _Cell(value_61)
                        value_63 = _Vector([value_62], 1)
                        local_t2p_l1174_300cd6e339_63 = _roots.bind(_Cell(value_63))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_65 = _roots.keep(local_t2p_l1174_300cd6e339_63)
                    value_66 = value_65
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("Symbol")
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(True)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_57, value_59, value_67, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_53, value_71)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_73 = state.global____npm_cache_packages_e149b34141797f1bdf_8513f2387f.get()
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("Error")
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell(True)
                _stmt_stack[-1].append(value_76)
                value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_75, value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = "captureStackTrace"
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_78, value_81)
                value_83 = value_82
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                if value_86:
                    value_88 = _Cell("Error")
                    _stmt_stack[-1].append(value_88)
                    value_89 = _Cell(True)
                    _stmt_stack[-1].append(value_89)
                    value_90 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_88, value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = _Cell("captureStackTrace")
                    _stmt_stack[-1].append(value_92)
                    value_93 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_91, value_92)
                    _stmt_stack[-1].append(value_93)
                    value_87 = value_93
                else:
                    value_94 = _Cell("")
                    _stmt_stack[-1].append(value_94)
                    value_95 = _Cell(0.0)
                    _stmt_stack[-1].append(value_95)
                    value_96 = _Cell("(..._args) => { }")
                    _stmt_stack[-1].append(value_96)
                    value_97 = _Cell(False)
                    _stmt_stack[-1].append(value_97)
                    value_98 = _Cell(True)
                    _stmt_stack[-1].append(value_98)
                    def value_99():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_289392b10f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_99()
                        return _Function(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_289392b10f, invoke, clone, state._function_code(unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_289392b10f), (state, ))
                    value_100 = _roots.keep(value_99())
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_94, value_95, value_96, value_97, value_98, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_87 = value_102
                value_103 = _Cell(value_87)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_103)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_105 = state.global____npm_cache_packages_e149b34141797f1bdf_299fd24ed0.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:1449")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("cached")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(1.0)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("function cached(getter) {\n    return new Cached(getter);\n}")
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(True)
                _stmt_stack[-1].append(value_112)
                def value_113():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_113()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_d43d3dc08a), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_107, value_108, value_109, value_110, value_111, value_112, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_120 = _Cell("")
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(0.0)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("() => {\n    // Skip the probe under `jitless`: strict CSPs report the caught `new Function` as a `securitypolicyviolation` even though the throw is swallowed.\n    if (globalConfig.jitless) {\n        return false;\n    }\n    // @ts-ignore\n    if (typeof navigator !== \"undefined\" && navigator?.userAgent?.includes(\"Cloudflare\")) {\n        return false;\n    }\n    try {\n        const F = Function;\n        new F(\"\");\n        return true;\n    }\n    catch (_) {\n        return false;\n    }\n}")
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(False)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell(True)
                        _stmt_stack[-1].append(value_124)
                        def value_125():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_125()
                            return _Function(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1, invoke, clone, state._function_code(unit_ad57b99a2732.fn____npm_cache_packages_e149b34141797f1bdf_1135fc67e1), (state, ))
                        value_126 = _roots.keep(value_125())
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_120, value_121, value_122, value_123, value_124, value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _roots.keep(_Vector([value_129], 1))
                        local_t2p_l1175_28e549dce9_130 = _roots.bind(_Cell(value_130))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_132 = _roots.keep(local_t2p_l1175_28e549dce9_130)
                    value_133 = value_132
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("cached")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_117, value_119, value_134, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_140 = state.global____npm_cache_packages_e149b34141797f1bdf_e163909798.get()
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("getParsedType")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(1.0)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("(data) => {\n    const t = typeof data;\n    switch (t) {\n        case \"undefined\":\n            return \"undefined\";\n        case \"string\":\n            return \"string\";\n        case \"number\":\n            return Number.isNaN(data) ? \"nan\" : \"number\";\n        case \"boolean\":\n            return \"boolean\";\n        case \"function\":\n            return \"function\";\n        case \"bigint\":\n            return \"bigint\";\n        case \"symbol\":\n            return \"symbol\";\n        case \"object\":\n            if (Array.isArray(data)) {\n                return \"array\";\n            }\n            if (data === null) {\n                return \"null\";\n            }\n            if (data.then && typeof data.then === \"function\" && data.catch && typeof data.catch === \"function\") {\n                return \"promise\";\n            }\n            if (typeof Map !== \"undefined\" && data instanceof Map) {\n                return \"map\";\n            }\n            if (typeof Set !== \"undefined\" && data instanceof Set) {\n                return \"set\";\n            }\n            if (typeof Date !== \"undefined\" && data instanceof Date) {\n                return \"date\";\n            }\n            // @ts-ignore\n            if (typeof File !== \"undefined\" && data instanceof File) {\n                return \"file\";\n            }\n            return \"object\";\n        default:\n            throw new Error(`Unknown data type: ${t}`);\n    }\n}")
                _stmt_stack[-1].append(value_144)
                value_145 = _Cell(False)
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell(True)
                _stmt_stack[-1].append(value_146)
                def value_147():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_48239309cc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_147()
                    return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_48239309cc, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_48239309cc), (state, ))
                value_148 = _roots.keep(value_147())
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_142, value_143, value_144, value_145, value_146, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_141, value_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_153 = state.global____npm_cache_packages_e149b34141797f1bdf_14e47328c1.get()
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell("Set")
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell(True)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_155, value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_159 = "string"
                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                value_161 = _Cell(value_160)
                                value_162 = "number"
                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                value_164 = _Cell(value_163)
                                value_165 = "symbol"
                                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                value_167 = _Cell(value_166)
                                value_168 = _Vector([value_161, value_164, value_167], 3)
                                local_t2p_l1176_0132ea759c_168 = _roots.bind(_Cell(value_168))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_170 = _roots.keep(local_t2p_l1176_0132ea759c_168)
                            value_171 = value_170
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _roots.keep(_Vector([value_174], 1))
                        local_t2p_l1177_430b8f22ad_175 = _roots.bind(_Cell(value_175))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_177 = _roots.keep(local_t2p_l1177_430b8f22ad_175)
                    value_178 = value_177
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_158, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_154, value_181)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_183 = state.global____npm_cache_packages_e149b34141797f1bdf_8dd50283d5.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell("Set")
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(True)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_185, value_186)
                _stmt_stack[-1].append(value_187)
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_189 = "string"
                                value_190 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_189,))
                                value_191 = _Cell(value_190)
                                value_192 = "number"
                                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                value_194 = _Cell(value_193)
                                value_195 = "bigint"
                                value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                                value_197 = _Cell(value_196)
                                value_198 = "boolean"
                                value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                                value_200 = _Cell(value_199)
                                value_201 = "symbol"
                                value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                                value_203 = _Cell(value_202)
                                value_204 = "undefined"
                                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                                value_206 = _Cell(value_205)
                                value_207 = _Vector([value_191, value_194, value_197, value_200, value_203, value_206], 6)
                                local_t2p_l1178_c094519707_207 = _roots.bind(_Cell(value_207))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_209 = _roots.keep(local_t2p_l1178_c094519707_207)
                            value_210 = value_209
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = _roots.keep(_Vector([value_213], 1))
                        local_t2p_l1179_e093c216ba_214 = _roots.bind(_Cell(value_214))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_216 = _roots.keep(local_t2p_l1179_e093c216ba_214)
                    value_217 = value_216
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_188, value_218)
                _stmt_stack[-1].append(value_219)
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_184, value_220)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_222 = state.global____npm_cache_packages_e149b34141797f1bdf_c386d22ab9.get()
                _stmt_stack[-1].append(value_222)
                value_223 = _Cell(value_222)
                _stmt_stack[-1].append(value_223)
                value_224 = _Cell("")
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(0.0)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("() => ({\n    safeint: [Number.MIN_SAFE_INTEGER, Number.MAX_SAFE_INTEGER],\n    int32: [-2147483648, 2147483647],\n    uint32: [0, 4294967295],\n    float32: [-3.4028234663852886e38, 3.4028234663852886e38],\n    float64: [-Number.MAX_VALUE, Number.MAX_VALUE],\n})")
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(False)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell(True)
                _stmt_stack[-1].append(value_228)
                def value_229():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_0116134e03(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_229()
                    return _Function(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_0116134e03, invoke, clone, state._function_code(unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_0116134e03), (state, ))
                value_230 = _roots.keep(value_229())
                value_231 = _Cell(value_230)
                _stmt_stack[-1].append(value_231)
                value_232 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_224, value_225, value_226, value_227, value_228, value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_234)
                value_235 = _Cell(value_234)
                _stmt_stack[-1].append(value_235)
                with _roots.heap.scope_context:
                    try:
                        value_236 = _Vector([], 0)
                        local_t2p_l1180_69ee3a64e9_236 = _roots.bind(_Cell(value_236))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_238 = _roots.keep(local_t2p_l1180_69ee3a64e9_236)
                    value_239 = value_238
                value_240 = _Cell(value_239)
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell("")
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(False)
                _stmt_stack[-1].append(value_242)
                value_243 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_233, value_235, value_240, value_241, value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_223, value_244)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_246 = state.global____npm_cache_packages_e149b34141797f1bdf_01d8bf9ed3.get()
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_248 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_248)
                        local_t2p_l1181_a60fc97425_248 = value_248
                        _roots.scopes[-1].append(local_t2p_l1181_a60fc97425_248)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_250 = local_t2p_l1181_a60fc97425_248
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell("int64")
                        _stmt_stack[-1].append(value_252)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_253 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_253)
                                value_254 = _Cell(True)
                                _stmt_stack[-1].append(value_254)
                                value_255 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_253, value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                with _roots.heap.scope_context:
                                    try:
                                        value_259 = "-9223372036854775808"
                                        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                        value_261 = _Cell(value_260)
                                        value_262 = _Vector([value_261], 1)
                                        local_t2p_l1182_251035fd7c_262 = _roots.bind(_Cell(value_262))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_264 = _roots.keep(local_t2p_l1182_251035fd7c_262)
                                    value_265 = value_264
                                value_266 = _Cell(value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_267)
                                value_268 = _Cell(True)
                                _stmt_stack[-1].append(value_268)
                                value_269 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_256, value_258, value_266, value_267, value_268)
                                _stmt_stack[-1].append(value_269)
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_271)
                                value_272 = _Cell(True)
                                _stmt_stack[-1].append(value_272)
                                value_273 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_271, value_272)
                                _stmt_stack[-1].append(value_273)
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_275)
                                value_276 = _Cell(value_275)
                                _stmt_stack[-1].append(value_276)
                                with _roots.heap.scope_context:
                                    try:
                                        value_277 = "9223372036854775807"
                                        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                                        value_279 = _Cell(value_278)
                                        value_280 = _Vector([value_279], 1)
                                        local_t2p_l1183_8fe28f77ba_280 = _roots.bind(_Cell(value_280))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_282 = _roots.keep(local_t2p_l1183_8fe28f77ba_280)
                                    value_283 = value_282
                                value_284 = _Cell(value_283)
                                _stmt_stack[-1].append(value_284)
                                value_285 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_285)
                                value_286 = _Cell(True)
                                _stmt_stack[-1].append(value_286)
                                value_287 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_274, value_276, value_284, value_285, value_286)
                                _stmt_stack[-1].append(value_287)
                                value_288 = _Cell(value_287)
                                _stmt_stack[-1].append(value_288)
                                value_289 = _roots.keep(_Vector([value_270, value_288], 2))
                                local_t2p_l1184_b10d0301a2_289 = _roots.bind(_Cell(value_289))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_291 = _roots.keep(local_t2p_l1184_b10d0301a2_289)
                            value_292 = value_291
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_293)
                        _stmt_stack[-1].append(value_294)
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_251, value_252, value_295)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_297 = local_t2p_l1181_a60fc97425_248
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell("uint64")
                        _stmt_stack[-1].append(value_299)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_300 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_300)
                                value_301 = _Cell(True)
                                _stmt_stack[-1].append(value_301)
                                value_302 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_300, value_301)
                                _stmt_stack[-1].append(value_302)
                                value_303 = _Cell(value_302)
                                _stmt_stack[-1].append(value_303)
                                value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_304)
                                value_305 = _Cell(value_304)
                                _stmt_stack[-1].append(value_305)
                                with _roots.heap.scope_context:
                                    try:
                                        value_306 = 0.0
                                        value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_306,))
                                        value_308 = _Cell(value_307)
                                        value_309 = _Vector([value_308], 1)
                                        local_t2p_l1185_7b73861719_309 = _roots.bind(_Cell(value_309))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_311 = _roots.keep(local_t2p_l1185_7b73861719_309)
                                    value_312 = value_311
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell(True)
                                _stmt_stack[-1].append(value_315)
                                value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_303, value_305, value_313, value_314, value_315)
                                _stmt_stack[-1].append(value_316)
                                value_317 = _Cell(value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_318)
                                value_319 = _Cell(True)
                                _stmt_stack[-1].append(value_319)
                                value_320 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_318, value_319)
                                _stmt_stack[-1].append(value_320)
                                value_321 = _Cell(value_320)
                                _stmt_stack[-1].append(value_321)
                                value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_322)
                                value_323 = _Cell(value_322)
                                _stmt_stack[-1].append(value_323)
                                with _roots.heap.scope_context:
                                    try:
                                        value_324 = "18446744073709551615"
                                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_324,))
                                        value_326 = _Cell(value_325)
                                        value_327 = _Vector([value_326], 1)
                                        local_t2p_l1186_950a6d2e5f_327 = _roots.bind(_Cell(value_327))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_329 = _roots.keep(local_t2p_l1186_950a6d2e5f_327)
                                    value_330 = value_329
                                value_331 = _Cell(value_330)
                                _stmt_stack[-1].append(value_331)
                                value_332 = _Cell("BigInt")
                                _stmt_stack[-1].append(value_332)
                                value_333 = _Cell(True)
                                _stmt_stack[-1].append(value_333)
                                value_334 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_321, value_323, value_331, value_332, value_333)
                                _stmt_stack[-1].append(value_334)
                                value_335 = _Cell(value_334)
                                _stmt_stack[-1].append(value_335)
                                value_336 = _roots.keep(_Vector([value_317, value_335], 2))
                                local_t2p_l1187_2a81d63ded_336 = _roots.bind(_Cell(value_336))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_338 = _roots.keep(local_t2p_l1187_2a81d63ded_336)
                            value_339 = value_338
                        value_340 = _Cell(value_339)
                        _stmt_stack[-1].append(value_340)
                        value_341 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_298, value_299, value_342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_344 = local_t2p_l1181_a60fc97425_248
                    value_345 = value_344
                value_346 = _Cell(value_345)
                _stmt_stack[-1].append(value_346)
                value_347 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_247, value_346)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_348 = state.global____npm_cache_packages_e149b34141797f1bdf_f4f8b55836.get()
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                value_350 = _Cell("/[\\uD800-\\uDBFF]/")
                _stmt_stack[-1].append(value_350)
                value_351 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_350)
                _stmt_stack[-1].append(value_351)
                value_352 = _Cell(value_351)
                _stmt_stack[-1].append(value_352)
                value_353 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_349, value_352)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_354 = state.global____npm_cache_packages_e149b34141797f1bdf_0e9ae3bef3.get()
                _stmt_stack[-1].append(value_354)
                value_355 = _Cell(value_354)
                _stmt_stack[-1].append(value_355)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_356 = _Cell("Class")
                        _stmt_stack[-1].append(value_356)
                        value_357 = _Cell(False)
                        _stmt_stack[-1].append(value_357)
                        value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_356, value_357)
                        _stmt_stack[-1].append(value_358)
                        local_t2p_l1188_6e0034f751_358 = value_358
                        _roots.scopes[-1].append(local_t2p_l1188_6e0034f751_358)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        local_t2p_l1189_3bb59b895a_360 = value_360
                        _roots.scopes[-1].append(local_t2p_l1189_3bb59b895a_360)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_362 = _Cell("Class")
                        _stmt_stack[-1].append(value_362)
                        value_363 = local_t2p_l1188_6e0034f751_358
                        value_364 = _Cell(value_363)
                        _stmt_stack[-1].append(value_364)
                        def value_365(capture0):
                            def invoke(argument1, argument2, argument3):
                                return unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_38165026b8(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                value_366 = capture0.get()
                                value_367 = _Cell(value_366)
                                return value_365(value_367)
                            return _Function(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_38165026b8, invoke, clone, state._function_code(unit_eff2fff6b687.fn____npm_cache_packages_e149b34141797f1bdf_38165026b8), (state, capture0,))
                        value_368 = _roots.keep(value_365(value_364))
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = local_t2p_l1189_3bb59b895a_360
                        value_371 = _Cell(value_370)
                        _stmt_stack[-1].append(value_371)
                        value_372 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsSourceClassNew_85572____df59c64811(state, value_362, value_369, value_371)
                        _stmt_stack[-1].append(value_372)
                        local_t2p_l1190_7168b3a1f4_372 = value_372
                        _roots.scopes[-1].append(local_t2p_l1190_7168b3a1f4_372)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_374 = local_t2p_l1190_7168b3a1f4_372
                        value_375 = _Cell(value_374)
                        _stmt_stack[-1].append(value_375)
                        value_376 = _Cell("prototype")
                        _stmt_stack[-1].append(value_376)
                        value_377 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_375, value_376)
                        _stmt_stack[-1].append(value_377)
                        local_t2p_l1191_f17017950f_377 = value_377
                        _roots.scopes[-1].append(local_t2p_l1191_f17017950f_377)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_379 = local_t2p_l1188_6e0034f751_358
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = local_t2p_l1190_7168b3a1f4_372
                        value_382 = _Cell(value_381)
                        _stmt_stack[-1].append(value_382)
                        value_383 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_380, value_382)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_384 = local_t2p_l1190_7168b3a1f4_372
                    value_385 = value_384
                value_386 = _Cell(value_385)
                _stmt_stack[-1].append(value_386)
                value_387 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_355, value_386)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_388 = state.global____npm_cache_packages_e149b34141797f1bdf_0267c40aaf.get()
                _stmt_stack[-1].append(value_388)
                value_389 = _Cell(value_388)
                _stmt_stack[-1].append(value_389)
                value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_390)
                value_391 = _Cell(value_390)
                _stmt_stack[-1].append(value_391)
                value_392 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_389, value_391)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_393 = state.global____npm_cache_packages_e149b34141797f1bdf_e3860b7509.get()
                _stmt_stack[-1].append(value_393)
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = False
                value_396 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_395,))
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
                value_399 = state.global____npm_cache_packages_e149b34141797f1bdf_8ac071e138.get()
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(value_399)
                _stmt_stack[-1].append(value_400)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_401 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_401)
                        local_t2p_l1192_c7aab0fa79_401 = value_401
                        _roots.scopes[-1].append(local_t2p_l1192_c7aab0fa79_401)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_403 = local_t2p_l1192_c7aab0fa79_401
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell("configurable")
                        _stmt_stack[-1].append(value_405)
                        value_406 = True
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_406,))
                        _stmt_stack[-1].append(value_407)
                        value_408 = _Cell(value_407)
                        _stmt_stack[-1].append(value_408)
                        value_409 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_404, value_405, value_408)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_410 = local_t2p_l1192_c7aab0fa79_401
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell("get")
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell("get")
                        _stmt_stack[-1].append(value_413)
                        value_414 = _Cell(0.0)
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell("get() {\n        broke = true;\n        return undefined;\n    }")
                        _stmt_stack[-1].append(value_415)
                        value_416 = _Cell(False)
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell(True)
                        _stmt_stack[-1].append(value_417)
                        def value_418():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_418()
                            return _Function(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17, invoke, clone, state._function_code(unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_ed714ada17), (state, ))
                        value_419 = _roots.keep(value_418())
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_413, value_414, value_415, value_416, value_417, value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_411, value_412, value_422)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_424 = local_t2p_l1192_c7aab0fa79_401
                    value_425 = value_424
                value_426 = _Cell(value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_400, value_426)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_428 = state.global____npm_cache_packages_e149b34141797f1bdf_def400f395.get()
                _stmt_stack[-1].append(value_428)
                value_429 = _Cell(value_428)
                _stmt_stack[-1].append(value_429)
                value_430 = "~constantCatch"
                value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                _stmt_stack[-1].append(value_431)
                value_432 = _Cell(value_431)
                _stmt_stack[-1].append(value_432)
                value_433 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_429, value_432)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895, unit_05c5b9600a1d
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc4435d895 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6(state, local_t2p_l1256_db7b8302ba_0, local_t2p_l1257_e4bec27cc2_1, local_t2p_l1258_ee2b8dadb8_2, local_t2p_l1259_a8d27df13c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6, unit_a6ebd21cccb4, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_64b2cd0bb6 = True
    with state._heap.frame(state, (local_t2p_l1256_db7b8302ba_0, local_t2p_l1257_e4bec27cc2_1, local_t2p_l1258_ee2b8dadb8_2, local_t2p_l1259_a8d27df13c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1257_e4bec27cc2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1259_a8d27df13c_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1256_db7b8302ba_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1259_a8d27df13c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_47daa492c9(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9(state, local_t2p_l1282_a3c76ab328_0, local_t2p_l1283_c52587626a_1, local_t2p_l1284_8eb395771a_2, local_t2p_l1285_349f76df3f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9b5879adc9 = True
    with state._heap.frame(state, (local_t2p_l1282_a3c76ab328_0, local_t2p_l1283_c52587626a_1, local_t2p_l1284_8eb395771a_2, local_t2p_l1285_349f76df3f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l1283_c52587626a_1.get()
                        local_t2p_l1286_6858a65314_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l1286_6858a65314_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_7 = "_getter"
                        value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_7,))
                        local_t2p_l1287_6c91ae2312_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l1287_6c91ae2312_8)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_10 = local_t2p_l1284_8eb395771a_2.get()
                            local_t2p_l1288_bb17b16ab2_10 = value_10
                            _roots.scopes[-1].append(local_t2p_l1288_bb17b16ab2_10)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_12 = local_t2p_l1286_6858a65314_5
                            value_13 = _Cell(value_12)
                            _stmt_stack[-1].append(value_13)
                            value_14 = local_t2p_l1287_6c91ae2312_8
                            value_15 = _Cell(value_14)
                            _stmt_stack[-1].append(value_15)
                            value_16 = local_t2p_l1288_bb17b16ab2_10
                            value_17 = _Cell(value_16)
                            _stmt_stack[-1].append(value_17)
                            value_18 = _Cell(True)
                            _stmt_stack[-1].append(value_18)
                            value_19 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_13, value_15, value_17, value_18)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_20 = local_t2p_l1288_bb17b16ab2_10
                        value_21 = value_20
                    value_22 = _roots.keep(value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = local_t2p_l1283_c52587626a_1.get()
                        local_t2p_l1289_4acf7b4858_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l1289_4acf7b4858_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_25 = "_value"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        local_t2p_l1290_1f4f246d68_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l1290_1f4f246d68_26)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = _Cell("undefined")
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(True)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_28, value_29)
                            _stmt_stack[-1].append(value_30)
                            local_t2p_l1291_6c83bfb5c3_30 = value_30
                            _roots.scopes[-1].append(local_t2p_l1291_6c83bfb5c3_30)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_32 = local_t2p_l1289_4acf7b4858_23
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l1290_1f4f246d68_26
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l1291_6c83bfb5c3_30
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(True)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_33, value_35, value_37, value_38)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = local_t2p_l1291_6c83bfb5c3_30
                        value_41 = value_40
                    value_42 = _roots.keep(value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_43)
                return value_43
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8(state, local_t2p_l1375_ec670c2adc_0, local_t2p_l1376_1843ceeb01_1, local_t2p_l1377_36a11e78b3_2, local_t2p_l1378_074fdf6454_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8, unit_4412a4f85fff, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca856125f8 = True
    with state._heap.frame(state, (local_t2p_l1375_ec670c2adc_0, local_t2p_l1376_1843ceeb01_1, local_t2p_l1377_36a11e78b3_2, local_t2p_l1378_074fdf6454_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1376_1843ceeb01_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1378_074fdf6454_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1375_ec670c2adc_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1378_074fdf6454_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1378_074fdf6454_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1378_074fdf6454_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_0cd6a0e47d(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b = False
def fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b(state, local_t2p_l1404_188807efad_0, local_t2p_l1405_b7bec9590d_1, local_t2p_l1406_76b3f97177_2, local_t2p_l1407_8ae3dcc2cb_3, local_t2p_l1408_9f7670c680_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_78fe5d520b = True
    with state._heap.frame(state, (local_t2p_l1404_188807efad_0, local_t2p_l1405_b7bec9590d_1, local_t2p_l1406_76b3f97177_2, local_t2p_l1407_8ae3dcc2cb_3, local_t2p_l1408_9f7670c680_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1404_188807efad_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1408_9f7670c680_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_7, value_9)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d = False
def fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d(state, local_t2p_l1461_aebc4dd60f_0, local_t2p_l1462_2b7c72c32e_1, local_t2p_l1463_1d138152f1_2, local_t2p_l1464_3128207296_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d, unit_4412a4f85fff, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_c as unit_4412a4f85fff
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6674b3c53d = True
    with state._heap.frame(state, (local_t2p_l1461_aebc4dd60f_0, local_t2p_l1462_2b7c72c32e_1, local_t2p_l1463_1d138152f1_2, local_t2p_l1464_3128207296_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1462_2b7c72c32e_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1464_3128207296_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1461_aebc4dd60f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1464_3128207296_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4412a4f85fff.fn____npm_cache_packages_e149b34141797f1bdf_b2f2340d6b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6(state, local_t2p_l1495_4f1b626b35_0, local_t2p_l1496_8947c97303_1, local_t2p_l1497_9cb091352b_2, local_t2p_l1498_b2674d39a4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4e8007f9c6 = True
    with state._heap.frame(state, (local_t2p_l1495_4f1b626b35_0, local_t2p_l1496_8947c97303_1, local_t2p_l1497_9cb091352b_2, local_t2p_l1498_b2674d39a4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1495_4f1b626b35_0.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d = False
def fn____npm_cache_packages_e149b34141797f1bdf_d21083007d(state, local_t2p_l1552_aea2c7e525_0, local_t2p_l1553_65593a3de1_1, local_t2p_l1554_cf2f9aaa97_2, local_t2p_l1555_c640b6518d_3, local_t2p_l1556_7a531d00b9_4, local_t2p_l1557_d39b357e03_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d21083007d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d, unit_b64f2ca93958, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d21083007d = True
    with state._heap.frame(state, (local_t2p_l1552_aea2c7e525_0, local_t2p_l1553_65593a3de1_1, local_t2p_l1554_cf2f9aaa97_2, local_t2p_l1555_c640b6518d_3, local_t2p_l1556_7a531d00b9_4, local_t2p_l1557_d39b357e03_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1552_aea2c7e525_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1553_65593a3de1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1557_d39b357e03_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1554_cf2f9aaa97_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1555_c640b6518d_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1556_7a531d00b9_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1557_d39b357e03_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l1557_d39b357e03_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1557_d39b357e03_5.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(2.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1557_d39b357e03_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(3.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_dea4a54694(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28, value_33, value_38)
                _stmt_stack[-1].append(value_39)
                _roots.operands[0].append(value_39)
                return value_39
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa = False
def fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa(state, local_t2p_l1558_54aa10e485_0, local_t2p_l1559_4bd30f882e_1, local_t2p_l1560_43509ccb20_2, local_t2p_l1561_edcb7472f4_3, local_t2p_l1562_371ed14b4b_4, local_t2p_l1563_0b31a137e5_5, local_t2p_l1564_e5776ec7dd_6, local_t2p_l1565_1c867710b4_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa, unit_232313f05355, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_123d31d3fa = True
    with state._heap.frame(state, (local_t2p_l1558_54aa10e485_0, local_t2p_l1559_4bd30f882e_1, local_t2p_l1560_43509ccb20_2, local_t2p_l1561_edcb7472f4_3, local_t2p_l1562_371ed14b4b_4, local_t2p_l1563_0b31a137e5_5, local_t2p_l1564_e5776ec7dd_6, local_t2p_l1565_1c867710b4_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1559_4bd30f882e_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1566_95039040d1_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1566_95039040d1_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l1566_95039040d1_11
                    value_14 = value_13.tag
                    value_15 = value_14 == 0
                    value_16 = value_15
                    if not value_15:
                        value_17 = local_t2p_l1566_95039040d1_11
                        value_18 = value_17.tag
                        value_19 = value_18 == 1
                        value_16 = value_19
                    if value_16:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l1558_54aa10e485_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_25 = _Vector([], 0)
                                            local_t2p_l1567_78e24b75a8_25 = _roots.bind(_Cell(value_25))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_27 = _roots.keep(local_t2p_l1567_78e24b75a8_25)
                                        value_28 = value_27
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("getter")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_29, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l1568_1f96886123_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l1568_1f96886123_32)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l1559_4bd30f882e_1.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l1568_1f96886123_32
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_35, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l1568_1f96886123_32
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_20 = value_41
                    else:
                        value_42 = local_t2p_l1566_95039040d1_11
                        value_20 = value_42
                    value_43 = _roots.keep(value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l1569_796877d639_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l1569_796877d639_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l1569_796877d639_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "has"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l1570_7c3e50e5c3_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1570_7c3e50e5c3_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l1569_796877d639_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l1570_7c3e50e5c3_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1571_b53a56d587_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1571_b53a56d587_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l1571_b53a56d587_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l1569_796877d639_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l1570_7c3e50e5c3_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_67 = local_t2p_l1559_4bd30f882e_1.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l1565_1c867710b4_7.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_70, value_72], 2))
                            local_t2p_l1572_4daf635c62_73 = _roots.bind(_Cell(value_73))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l1572_4daf635c62_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                _roots.operands[0].append(value_79)
                return value_79
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5(state, local_t2p_l1579_8206e46504_0, local_t2p_l1580_1909955480_1, local_t2p_l1581_2d87df055c_2, local_t2p_l1582_c8f5bd2fef_3, local_t2p_l1583_a645ce4491_4, local_t2p_l1584_dc044e874b_5, local_t2p_l1585_321631bf4c_6, local_t2p_l1586_768e866e13_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5, unit_232313f05355, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b293e8f0f5 = True
    with state._heap.frame(state, (local_t2p_l1579_8206e46504_0, local_t2p_l1580_1909955480_1, local_t2p_l1581_2d87df055c_2, local_t2p_l1582_c8f5bd2fef_3, local_t2p_l1583_a645ce4491_4, local_t2p_l1584_dc044e874b_5, local_t2p_l1585_321631bf4c_6, local_t2p_l1586_768e866e13_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l1580_1909955480_1.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l1587_003c71ccc2_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l1587_003c71ccc2_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l1587_003c71ccc2_11
                    value_14 = value_13.tag
                    value_15 = value_14 == 0
                    value_16 = value_15
                    if not value_15:
                        value_17 = local_t2p_l1587_003c71ccc2_11
                        value_18 = value_17.tag
                        value_19 = value_18 == 1
                        value_16 = value_19
                    if value_16:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_21 = local_t2p_l1579_8206e46504_0.get()
                                    _stmt_stack[-1].append(value_21)
                                    value_22 = _Cell(value_21)
                                    _stmt_stack[-1].append(value_22)
                                    value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_23)
                                    value_24 = _Cell(value_23)
                                    _stmt_stack[-1].append(value_24)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_25 = _Vector([], 0)
                                            local_t2p_l1588_00f54d98b5_25 = _roots.bind(_Cell(value_25))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_27 = _roots.keep(local_t2p_l1588_00f54d98b5_25)
                                        value_28 = value_27
                                    value_29 = _Cell(value_28)
                                    _stmt_stack[-1].append(value_29)
                                    value_30 = _Cell("getter")
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(True)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_22, value_24, value_29, value_30, value_31)
                                    _stmt_stack[-1].append(value_32)
                                    local_t2p_l1589_cb5f17c588_32 = value_32
                                    _roots.scopes[-1].append(local_t2p_l1589_cb5f17c588_32)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_34 = local_t2p_l1580_1909955480_1.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = local_t2p_l1589_cb5f17c588_32
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_35, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l1589_cb5f17c588_32
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_20 = value_41
                    else:
                        value_42 = local_t2p_l1587_003c71ccc2_11
                        value_20 = value_42
                    value_43 = _roots.keep(value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l1590_bf43ab69f7_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l1590_bf43ab69f7_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l1590_bf43ab69f7_46
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = "deleteProperty"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l1591_6a01b3a610_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l1591_6a01b3a610_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l1590_bf43ab69f7_46
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = local_t2p_l1591_6a01b3a610_53
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l1592_e56ce52d78_59 = value_59
                        _roots.scopes[-1].append(local_t2p_l1592_e56ce52d78_59)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_61 = local_t2p_l1592_e56ce52d78_59
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l1590_bf43ab69f7_46
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l1591_6a01b3a610_53
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_67 = local_t2p_l1580_1909955480_1.get()
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l1586_768e866e13_7.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_70, value_72], 2))
                            local_t2p_l1593_28a1848bf9_73 = _roots.bind(_Cell(value_73))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l1593_28a1848bf9_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                _roots.operands[0].append(value_79)
                return value_79
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd = False
def fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd(state, local_t2p_l1687_333aa36c35_0, local_t2p_l1688_0a5879c86c_1, local_t2p_l1689_c3f853fbdd_2, local_t2p_l1690_235914cbbd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd, unit_b64f2ca93958, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bb4091a9fd = True
    with state._heap.frame(state, (local_t2p_l1687_333aa36c35_0, local_t2p_l1688_0a5879c86c_1, local_t2p_l1689_c3f853fbdd_2, local_t2p_l1690_235914cbbd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1688_0a5879c86c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1690_235914cbbd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1687_333aa36c35_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1690_235914cbbd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1690_235914cbbd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1690_235914cbbd_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1690_235914cbbd_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_3b2bb47112(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c23430f173(state, local_t2p_l1831_e26e602319_0, local_t2p_l1832_71b22adde8_1, local_t2p_l1833_9d67f16946_2, local_t2p_l1834_3aa752bfd6_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c23430f173"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173, unit_961bc577af81, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_0 as unit_961bc577af81
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c23430f173 = True
    with state._heap.frame(state, (local_t2p_l1831_e26e602319_0, local_t2p_l1832_71b22adde8_1, local_t2p_l1833_9d67f16946_2, local_t2p_l1834_3aa752bfd6_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1832_71b22adde8_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1834_3aa752bfd6_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1831_e26e602319_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1834_3aa752bfd6_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_961bc577af81.fn____npm_cache_packages_e149b34141797f1bdf_55ab8d0f6b(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e = False
def fn____npm_cache_packages_e149b34141797f1bdf_38852b367e(state, local_t2p_l1897_b3d2fb176d_0, local_t2p_l1898_567562dcd4_1, local_t2p_l1899_e0223ac5aa_2, local_t2p_l1900_6b9eb2f883_3, local_t2p_l1901_1e9e4abafe_4, local_t2p_l1902_d8903ce474_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_38852b367e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e, unit_232313f05355, unit_51fda80c043a, unit_72f18560c671, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_e as unit_72f18560c671
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_38852b367e = True
    with state._heap.frame(state, (local_t2p_l1897_b3d2fb176d_0, local_t2p_l1898_567562dcd4_1, local_t2p_l1899_e0223ac5aa_2, local_t2p_l1900_6b9eb2f883_3, local_t2p_l1901_1e9e4abafe_4, local_t2p_l1902_d8903ce474_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1902_d8903ce474_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_8, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    value_17 = local_t2p_l1898_567562dcd4_1.get()
                    _stmt_stack[-1].append(value_17)
                    value_16 = value_17
                else:
                    value_18 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:28206")
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell("own")
                    _stmt_stack[-1].append(value_19)
                    value_20 = _Cell(3.0)
                    _stmt_stack[-1].append(value_20)
                    value_21 = _Cell("function own(inst, key, value, enumerable = true) {\n    Object.defineProperty(inst, key, { configurable: true, writable: true, enumerable, value });\n    return value;\n}")
                    _stmt_stack[-1].append(value_21)
                    value_22 = _Cell(True)
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(True)
                    _stmt_stack[-1].append(value_23)
                    def value_24():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_24()
                        return _Function(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32, invoke, clone, state._function_code(unit_72f18560c671.fn____npm_cache_packages_e149b34141797f1bdf_4435f40d32), (state, ))
                    value_25 = _roots.keep(value_24())
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_18, value_19, value_20, value_21, value_22, value_23, value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_29)
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = local_t2p_l1902_d8903ce474_5.get()
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = local_t2p_l1897_b3d2fb176d_0.get()
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            with _roots.heap.scope_context:
                                try:
                                    value_35 = local_t2p_l1898_567562dcd4_1.get()
                                    local_t2p_l1903_468bfb5cb5_35 = value_35
                                    _roots.scopes[-1].append(local_t2p_l1903_468bfb5cb5_35)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_37 = local_t2p_l1903_468bfb5cb5_35
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = "bind"
                                    value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _Cell(value_40)
                                    _stmt_stack[-1].append(value_41)
                                    value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                    _stmt_stack[-1].append(value_42)
                                    local_t2p_l1904_b6d0284e8d_42 = value_42
                                    _roots.scopes[-1].append(local_t2p_l1904_b6d0284e8d_42)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l1903_468bfb5cb5_35
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = local_t2p_l1904_b6d0284e8d_42
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                    _stmt_stack[-1].append(value_48)
                                    local_t2p_l1905_5545156cf8_48 = value_48
                                    _roots.scopes[-1].append(local_t2p_l1905_5545156cf8_48)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = local_t2p_l1905_5545156cf8_48
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = local_t2p_l1903_468bfb5cb5_35
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l1904_b6d0284e8d_42
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                with _roots.heap.scope_context:
                                    try:
                                        value_56 = local_t2p_l1902_d8903ce474_5.get()
                                        value_57 = _Cell(value_56)
                                        value_58 = _Vector([value_57], 1)
                                        local_t2p_l1906_a90da381cf_58 = _roots.bind(_Cell(value_58))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_60 = _roots.keep(local_t2p_l1906_a90da381cf_58)
                                    value_61 = value_60
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = value_63
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _roots.keep(_Vector([value_32, value_34, value_65], 3))
                            local_t2p_l1907_0528553063_66 = _roots.bind(_Cell(value_66))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_68 = _roots.keep(local_t2p_l1907_0528553063_66)
                        value_69 = value_68
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = _Cell("own")
                    _stmt_stack[-1].append(value_71)
                    value_72 = _Cell(True)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_28, value_30, value_70, value_71, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_16 = value_73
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
            try:
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_74)
                return value_74
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4(state, local_t2p_l2035_adac0e9c46_0, local_t2p_l2036_27cc9f395a_1, local_t2p_l2037_9cbfb3c1ef_2, local_t2p_l2038_28969877e9_3, local_t2p_l2039_f8881fe749_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4, unit_377699ecef4b
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_2 as unit_377699ecef4b
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_214f9902b4 = True
    with state._heap.frame(state, (local_t2p_l2035_adac0e9c46_0, local_t2p_l2036_27cc9f395a_1, local_t2p_l2037_9cbfb3c1ef_2, local_t2p_l2038_28969877e9_3, local_t2p_l2039_f8881fe749_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2035_adac0e9c46_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2039_f8881fe749_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2036_27cc9f395a_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2037_9cbfb3c1ef_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_377699ecef4b.fn____npm_cache_packages_e149b34141797f1bdf_9af43a79ba(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71 = False
def fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71, unit_8bbb157562b1, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_60ebce1c71 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:811")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("jsonStringifyReplacer")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function jsonStringifyReplacer(_, value) {\n    if (typeof value === \"bigint\")\n        return value.toString();\n    return value;\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_f97301aa62), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4, unit_178ba6e42234, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_9 as unit_178ba6e42234
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_77d7718cb4 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:3130")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("objectClone")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function objectClone(obj) {\n    return Object.create(Object.getPrototypeOf(obj), Object.getOwnPropertyDescriptors(obj));\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_75668cff14(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_75668cff14, invoke, clone, state._function_code(unit_178ba6e42234.fn____npm_cache_packages_e149b34141797f1bdf_75668cff14), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806 = False
def fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806, unit_71a4a3d5067f, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_b as unit_71a4a3d5067f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_30e26e8806 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:7704")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("slugify")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(1.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function slugify(input) {\n    return input\n        .toLowerCase()\n        .trim()\n        .replace(/[^\\w\\s-]/g, \"\")\n        .replace(/[\\s_-]+/g, \"-\")\n        .replace(/^-+|-+$/g, \"\");\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_984258139c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_984258139c, invoke, clone, state._function_code(unit_71a4a3d5067f.fn____npm_cache_packages_e149b34141797f1bdf_984258139c), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540 = False
def fn____npm_cache_packages_e149b34141797f1bdf_65e3075540(state, local_t2p_l2140_a332380b36_0, local_t2p_l2141_f343ed8047_1, local_t2p_l2142_9ddc4df635_2, local_t2p_l2143_af3c324277_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65e3075540"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540, unit_a87369164ae0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_7 as unit_a87369164ae0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65e3075540 = True
    with state._heap.frame(state, (local_t2p_l2140_a332380b36_0, local_t2p_l2141_f343ed8047_1, local_t2p_l2142_9ddc4df635_2, local_t2p_l2143_af3c324277_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2141_f343ed8047_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2143_af3c324277_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2140_a332380b36_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2143_af3c324277_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a87369164ae0.fn____npm_cache_packages_e149b34141797f1bdf_7dec3d7976(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d = False
def fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d(state, local_t2p_l2160_492c193f66_0, local_t2p_l2161_f4c16a19cc_1, local_t2p_l2162_9f7c4d84a0_2, local_t2p_l2163_6d3055cabd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d, unit_62b9d80a1bba, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_4 as unit_62b9d80a1bba
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_88e25fd08d = True
    with state._heap.frame(state, (local_t2p_l2160_492c193f66_0, local_t2p_l2161_f4c16a19cc_1, local_t2p_l2162_9f7c4d84a0_2, local_t2p_l2163_6d3055cabd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2161_f4c16a19cc_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2163_6d3055cabd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2160_492c193f66_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2163_6d3055cabd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2163_6d3055cabd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_62b9d80a1bba.fn____npm_cache_packages_e149b34141797f1bdf_de7859826b(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d = False
def fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d, unit_8bbb157562b1, unit_a6ebd21cccb4
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_3 as unit_a6ebd21cccb4
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8720b2c42d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_util_js:18714")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("required")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(3.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function required(Class, schema, mask) {\n    const selected = mask ? new Set(maskedKeys(schema, mask)) : undefined;\n    const newShape = {};\n    mirrorShape(newShape, schema, Reflect.ownKeys(sourceShape(schema)), (value, key) => \n    // overwrite with non-optional\n    selected && !selected.has(key) ? value : new Class({ type: \"nonoptional\", innerType: value }));\n    return clone(schema, mergeDefs(schema._zod.def, { shape: newShape }));\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7, invoke, clone, state._function_code(unit_a6ebd21cccb4.fn____npm_cache_packages_e149b34141797f1bdf_fcd718bfc7), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f = False
def fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f(state, local_t2p_l2216_a79b808d12_0, local_t2p_l2217_917c6f84b1_1, local_t2p_l2218_286f39190c_2, local_t2p_l2219_71a3c29293_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f, unit_b64f2ca93958, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f:
        from pcc_npm_zod.units.v4.core.util_ddfb7f8cc2.functions import part_a as unit_b64f2ca93958
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0d81dea05f = True
    with state._heap.frame(state, (local_t2p_l2216_a79b808d12_0, local_t2p_l2217_917c6f84b1_1, local_t2p_l2218_286f39190c_2, local_t2p_l2219_71a3c29293_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2217_917c6f84b1_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2219_71a3c29293_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2216_a79b808d12_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2219_71a3c29293_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_b64f2ca93958.fn____npm_cache_packages_e149b34141797f1bdf_cd57e3d41a(state, value_6, value_8, value_10, value_15)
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
