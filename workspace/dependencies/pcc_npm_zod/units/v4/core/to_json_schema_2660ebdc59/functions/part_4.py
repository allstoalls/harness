# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1(state, local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1, unit_232313f05355, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d9bfb981a530, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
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
        from pcc_npm_zod.units.v4.core.to_json_schema_2660ebdc59.functions import part_f as unit_d9bfb981a530
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c1753034f1 = True
    with state._heap.frame(state, (local_t2p_l268_7121389634_0, local_t2p_l269_2fffba3d24_1, local_t2p_l270_e75ef8568a_2, local_t2p_l271_bf8de92c10_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("options")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l272_de3e04135b_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("types")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l273_599ca134c8_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l272_de3e04135b_7.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l271_bf8de92c10_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("anyOf")
                _stmt_stack[-1].append(value_17)
                value_18 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                                value_21 = _Cell("Array")
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(True)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                                _stmt_stack[-1].append(value_23)
                                local_t2p_l274_814c01004e_23 = value_23
                                _roots.scopes[-1].append(local_t2p_l274_814c01004e_23)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_25 = local_t2p_l274_814c01004e_23
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = "isArray"
                                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                                _stmt_stack[-1].append(value_30)
                                local_t2p_l275_13f950b6f8_30 = value_30
                                _roots.scopes[-1].append(local_t2p_l275_13f950b6f8_30)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_32 = local_t2p_l274_814c01004e_23
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = local_t2p_l275_13f950b6f8_30
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l276_55f02fefb6_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l276_55f02fefb6_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = local_t2p_l276_55f02fefb6_36
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l274_814c01004e_23
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = local_t2p_l275_13f950b6f8_30
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l272_de3e04135b_7.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = _roots.keep(_Vector([value_47], 1))
                                    local_t2p_l277_0aa4415d08_48 = _roots.bind(_Cell(value_48))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_50 = _roots.keep(local_t2p_l277_0aa4415d08_48)
                                value_51 = value_50
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = value_53
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_55)
                        value_57 = not (value_56)
                        value_58 = value_57
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        local_t2p_l278_ed361bf816_59 = _roots.bind(_Cell(value_59))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_61 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_61:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l278_ed361bf816_59.get()
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                                    value_65 = not (value_64)
                                    if value_65:
                                        def value_66():
                                            with _roots.heap.statement_context:
                                                value_67 = local_t2p_l272_de3e04135b_7.get()
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell(value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                                                _stmt_stack[-1].append(value_69)
                                                value_70 = _Cell(value_69)
                                                _stmt_stack[-1].append(value_70)
                                                value_71 = _Cell("length")
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_70, value_71)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = 0.0
                                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_74,))
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = _Cell(value_75)
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_73, value_76)
                                                value_78 = value_77
                                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_78,))
                                                _stmt_stack[-1].append(value_79)
                                                local_t2p_l278_ed361bf816_59.value = value_79
                                        value_66()
                                    else:
                                        def value_80():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_80()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l278_ed361bf816_59.get()
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_82)
                                    value_84 = not (value_83)
                                    if value_84:
                                        def value_85():
                                            with _roots.heap.statement_context:
                                                value_86 = local_t2p_l271_bf8de92c10_3.get()
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = _Cell(value_86)
                                                _stmt_stack[-1].append(value_87)
                                                value_88 = _Cell("type")
                                                _stmt_stack[-1].append(value_88)
                                                value_89 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_87, value_88)
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = _Cell("undefined")
                                                _stmt_stack[-1].append(value_91)
                                                value_92 = _Cell(True)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_91, value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_90, value_94)
                                                value_96 = not (value_95)
                                                value_97 = value_96
                                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_97,))
                                                _stmt_stack[-1].append(value_98)
                                                local_t2p_l278_ed361bf816_59.value = value_98
                                        value_85()
                                    else:
                                        def value_99():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_99()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_100 = local_t2p_l278_ed361bf816_59.get()
                    _stmt_stack[-1].append(value_100)
                    value_101 = value_100
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_102)
                if value_103:
                    _stmt_stack.append([])
                    try:
                        value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_104)
                        raise _Return(value_104)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l273_599ca134c8_11.get()
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                with _roots.heap.scope_context:
                    try:
                        value_107 = _Vector([], 0)
                        local_t2p_l279_6d31a1df08_107 = _roots.bind(_Cell(value_107))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_109 = _roots.keep(local_t2p_l279_6d31a1df08_107)
                    value_110 = value_109
                value_111 = _Cell(value_110)
                _stmt_stack[-1].append(value_111)
                value_112 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_113)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_115 = local_t2p_l272_de3e04135b_7.get()
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l280_ccb2842d97_119 = _roots.bind(_Cell(value_119))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l280_ccb2842d97_119.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(0.0)
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_122, value_123)
                        local_t2p_l281_864fd093f5_124 = value_124
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_126 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_128 = local_t2p_l281_864fd093f5_124
                                            value_129 = value_128 >= 0.0
                                            value_130 = value_129
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_130:
                                            break
                                        try:
                                            def value_131():
                                                nonlocal local_t2p_l281_864fd093f5_124
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_132 = local_t2p_l280_ccb2842d97_119.get()
                                                        _stmt_stack[-1].append(value_132)
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = local_t2p_l281_864fd093f5_124
                                                        value_135 = _Cell(value_134)
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_133, value_135)
                                                        _stmt_stack[-1].append(value_136)
                                                        local_t2p_l282_eccd916f33_136 = value_136
                                                        _roots.scopes[-1].append(local_t2p_l282_eccd916f33_136)
                                                    with _roots.heap.statement_context:
                                                        value_138 = _Cell("keys")
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = _Cell(False)
                                                        _stmt_stack[-1].append(value_139)
                                                        value_140 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_138, value_139)
                                                        _stmt_stack[-1].append(value_140)
                                                        local_t2p_l283_a60f7df81f_140 = value_140
                                                        _roots.scopes[-1].append(local_t2p_l283_a60f7df81f_140)
                                                    with _roots.heap.statement_context:
                                                        value_142 = _Cell("type")
                                                        _stmt_stack[-1].append(value_142)
                                                        value_143 = _Cell(False)
                                                        _stmt_stack[-1].append(value_143)
                                                        value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_142, value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        local_t2p_l284_dfa7d30a39_144 = value_144
                                                        _roots.scopes[-1].append(local_t2p_l284_dfa7d30a39_144)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_146 = local_t2p_l282_eccd916f33_136
                                                                value_147 = _Cell(value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                                                                value_149 = not (value_148)
                                                                value_150 = value_149
                                                                value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_150,))
                                                                _stmt_stack[-1].append(value_151)
                                                                local_t2p_l285_2425caa580_151 = value_151
                                                                _roots.scopes[-1].append(local_t2p_l285_2425caa580_151)
                                                            value_153 = local_t2p_l285_2425caa580_151
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_154)
                                                            if value_155:
                                                                value_157 = local_t2p_l285_2425caa580_151
                                                                value_156 = value_157
                                                            else:
                                                                value_158 = local_t2p_l282_eccd916f33_136
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_159)
                                                                value_161 = value_160
                                                                value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_161,))
                                                                _stmt_stack[-1].append(value_162)
                                                                value_163 = _Cell(value_162)
                                                                _stmt_stack[-1].append(value_163)
                                                                value_164 = "object"
                                                                value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = _Cell(value_165)
                                                                _stmt_stack[-1].append(value_166)
                                                                value_167 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_163, value_166)
                                                                value_168 = not (value_167)
                                                                value_169 = value_168
                                                                value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_169,))
                                                                _stmt_stack[-1].append(value_170)
                                                                value_156 = value_170
                                                            value_171 = _roots.keep(value_156)
                                                        value_172 = _Cell(value_171)
                                                        _stmt_stack[-1].append(value_172)
                                                        value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                                                        if value_173:
                                                            with _roots.heap.statement_context:
                                                                value_174 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_174)
                                                                raise _Return(value_174)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_175 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_to_json_schema_js:11044")
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = _Cell("compactTypeUnion")
                                                        _stmt_stack[-1].append(value_176)
                                                        value_177 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell("function compactTypeUnion(schema) {\n    const options = schema.anyOf;\n    if (!Array.isArray(options) || options.length === 0 || schema.type !== undefined)\n        return;\n    const types = [];\n    for (const option of options) {\n        if (!option || typeof option !== \"object\")\n            return;\n        // A branch that is itself a compactible union folds into this one — nested `anyOf` and a flat `type` array say the same thing. Compacting it first also makes the result independent of the order this pass walks the seen map in.\n        compactTypeUnion(option);\n        const keys = Object.keys(option);\n        if (keys.length !== 1 || keys[0] !== \"type\")\n            return;\n        const type = option.type;\n        for (const member of Array.isArray(type) ? type : [type]) {\n            if (typeof member !== \"string\")\n                return;\n            if (!types.includes(member))\n                types.push(member);\n        }\n    }\n    delete schema.anyOf;\n    // A `type` array must be non-empty and unique (metaschema); a single member is spelled as a bare string.\n    schema.type = types.length === 1 ? types[0] : types;\n}")
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell(True)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = _Cell(True)
                                                        _stmt_stack[-1].append(value_180)
                                                        def value_181():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_181()
                                                            return _Function(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880, invoke, clone, state._function_code(unit_d9bfb981a530.fn____npm_cache_packages_e149b34141797f1bdf_4ba506a880), (state, ))
                                                        value_182 = _roots.keep(value_181())
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_175, value_176, value_177, value_178, value_179, value_180, value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = _Cell(value_184)
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_186)
                                                        value_187 = _Cell(value_186)
                                                        _stmt_stack[-1].append(value_187)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_188 = local_t2p_l282_eccd916f33_136
                                                                value_189 = _Cell(value_188)
                                                                value_190 = _Vector([value_189], 1)
                                                                local_t2p_l286_8dc26dbca8_190 = _roots.bind(_Cell(value_190))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_192 = _roots.keep(local_t2p_l286_8dc26dbca8_190)
                                                            value_193 = value_192
                                                        value_194 = _Cell(value_193)
                                                        _stmt_stack[-1].append(value_194)
                                                        value_195 = _Cell("compactTypeUnion")
                                                        _stmt_stack[-1].append(value_195)
                                                        value_196 = _Cell(True)
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_185, value_187, value_194, value_195, value_196)
                                                        _stmt_stack[-1].append(value_197)
                                                    with _roots.heap.statement_context:
                                                        value_198 = local_t2p_l283_a60f7df81f_140
                                                        value_199 = _Cell(value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_200 = _Cell("Object")
                                                                _stmt_stack[-1].append(value_200)
                                                                value_201 = _Cell(True)
                                                                _stmt_stack[-1].append(value_201)
                                                                value_202 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_200, value_201)
                                                                _stmt_stack[-1].append(value_202)
                                                                local_t2p_l287_01dde00aec_202 = value_202
                                                                _roots.scopes[-1].append(local_t2p_l287_01dde00aec_202)
                                                            with _roots.heap.statement_context:
                                                                value_204 = local_t2p_l287_01dde00aec_202
                                                                value_205 = _Cell(value_204)
                                                                _stmt_stack[-1].append(value_205)
                                                                value_206 = "keys"
                                                                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                                                                _stmt_stack[-1].append(value_207)
                                                                value_208 = _Cell(value_207)
                                                                _stmt_stack[-1].append(value_208)
                                                                value_209 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_205, value_208)
                                                                _stmt_stack[-1].append(value_209)
                                                                local_t2p_l288_8122bdc4d3_209 = value_209
                                                                _roots.scopes[-1].append(local_t2p_l288_8122bdc4d3_209)
                                                            with _roots.heap.statement_context:
                                                                value_211 = local_t2p_l287_01dde00aec_202
                                                                value_212 = _Cell(value_211)
                                                                _stmt_stack[-1].append(value_212)
                                                                value_213 = local_t2p_l288_8122bdc4d3_209
                                                                value_214 = _Cell(value_213)
                                                                _stmt_stack[-1].append(value_214)
                                                                value_215 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_212, value_214)
                                                                _stmt_stack[-1].append(value_215)
                                                                local_t2p_l289_4cb4af9464_215 = value_215
                                                                _roots.scopes[-1].append(local_t2p_l289_4cb4af9464_215)
                                                            value_217 = local_t2p_l289_4cb4af9464_215
                                                            value_218 = _Cell(value_217)
                                                            _stmt_stack[-1].append(value_218)
                                                            value_219 = local_t2p_l287_01dde00aec_202
                                                            value_220 = _Cell(value_219)
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = local_t2p_l288_8122bdc4d3_209
                                                            value_222 = _Cell(value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_223 = local_t2p_l282_eccd916f33_136
                                                                    value_224 = _Cell(value_223)
                                                                    value_225 = _Vector([value_224], 1)
                                                                    local_t2p_l290_3751000242_225 = _roots.bind(_Cell(value_225))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_227 = _roots.keep(local_t2p_l290_3751000242_225)
                                                                value_228 = value_227
                                                            value_229 = _Cell(value_228)
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_218, value_220, value_222, value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = value_230
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_199, value_232)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_234 = local_t2p_l283_a60f7df81f_140
                                                                value_235 = _Cell(value_234)
                                                                _stmt_stack[-1].append(value_235)
                                                                value_236 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_235)
                                                                _stmt_stack[-1].append(value_236)
                                                                value_237 = _Cell(value_236)
                                                                _stmt_stack[-1].append(value_237)
                                                                value_238 = _Cell("length")
                                                                _stmt_stack[-1].append(value_238)
                                                                value_239 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_237, value_238)
                                                                _stmt_stack[-1].append(value_239)
                                                                value_240 = _Cell(value_239)
                                                                _stmt_stack[-1].append(value_240)
                                                                value_241 = 1.0
                                                                value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_241,))
                                                                _stmt_stack[-1].append(value_242)
                                                                value_243 = _Cell(value_242)
                                                                _stmt_stack[-1].append(value_243)
                                                                value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_240, value_243)
                                                                value_245 = not (value_244)
                                                                value_246 = value_245
                                                                value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_246,))
                                                                _stmt_stack[-1].append(value_247)
                                                                local_t2p_l291_5809a249c8_247 = value_247
                                                                _roots.scopes[-1].append(local_t2p_l291_5809a249c8_247)
                                                            value_249 = local_t2p_l291_5809a249c8_247
                                                            value_250 = _Cell(value_249)
                                                            _stmt_stack[-1].append(value_250)
                                                            value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_250)
                                                            if value_251:
                                                                value_253 = local_t2p_l291_5809a249c8_247
                                                                value_252 = value_253
                                                            else:
                                                                value_254 = local_t2p_l283_a60f7df81f_140
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = _Cell(value_256)
                                                                _stmt_stack[-1].append(value_257)
                                                                value_258 = 0.0
                                                                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_258,))
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = _Cell(value_259)
                                                                _stmt_stack[-1].append(value_260)
                                                                value_261 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_257, value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = _Cell(value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = "type"
                                                                value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = _Cell(value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_262, value_265)
                                                                value_267 = not (value_266)
                                                                value_268 = value_267
                                                                value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_268,))
                                                                _stmt_stack[-1].append(value_269)
                                                                value_252 = value_269
                                                            value_270 = _roots.keep(value_252)
                                                        value_271 = _Cell(value_270)
                                                        _stmt_stack[-1].append(value_271)
                                                        value_272 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_271)
                                                        if value_272:
                                                            with _roots.heap.statement_context:
                                                                value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_273)
                                                                raise _Return(value_273)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_274 = local_t2p_l284_dfa7d30a39_144
                                                        value_275 = _Cell(value_274)
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = local_t2p_l282_eccd916f33_136
                                                        value_277 = _Cell(value_276)
                                                        _stmt_stack[-1].append(value_277)
                                                        value_278 = _Cell("type")
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_277, value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_275, value_280)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_282 = _Cell("Array")
                                                                        _stmt_stack[-1].append(value_282)
                                                                        value_283 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_283)
                                                                        value_284 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_282, value_283)
                                                                        _stmt_stack[-1].append(value_284)
                                                                        local_t2p_l292_88a9b18506_284 = value_284
                                                                        _roots.scopes[-1].append(local_t2p_l292_88a9b18506_284)
                                                                    with _roots.heap.statement_context:
                                                                        value_286 = local_t2p_l292_88a9b18506_284
                                                                        value_287 = _Cell(value_286)
                                                                        _stmt_stack[-1].append(value_287)
                                                                        value_288 = "isArray"
                                                                        value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                                                        _stmt_stack[-1].append(value_289)
                                                                        value_290 = _Cell(value_289)
                                                                        _stmt_stack[-1].append(value_290)
                                                                        value_291 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_287, value_290)
                                                                        _stmt_stack[-1].append(value_291)
                                                                        local_t2p_l293_f687b2b006_291 = value_291
                                                                        _roots.scopes[-1].append(local_t2p_l293_f687b2b006_291)
                                                                    with _roots.heap.statement_context:
                                                                        value_293 = local_t2p_l292_88a9b18506_284
                                                                        value_294 = _Cell(value_293)
                                                                        _stmt_stack[-1].append(value_294)
                                                                        value_295 = local_t2p_l293_f687b2b006_291
                                                                        value_296 = _Cell(value_295)
                                                                        _stmt_stack[-1].append(value_296)
                                                                        value_297 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_294, value_296)
                                                                        _stmt_stack[-1].append(value_297)
                                                                        local_t2p_l294_45012bf809_297 = value_297
                                                                        _roots.scopes[-1].append(local_t2p_l294_45012bf809_297)
                                                                    value_299 = local_t2p_l294_45012bf809_297
                                                                    value_300 = _Cell(value_299)
                                                                    _stmt_stack[-1].append(value_300)
                                                                    value_301 = local_t2p_l292_88a9b18506_284
                                                                    value_302 = _Cell(value_301)
                                                                    _stmt_stack[-1].append(value_302)
                                                                    value_303 = local_t2p_l293_f687b2b006_291
                                                                    value_304 = _Cell(value_303)
                                                                    _stmt_stack[-1].append(value_304)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_305 = local_t2p_l284_dfa7d30a39_144
                                                                            value_306 = _Cell(value_305)
                                                                            _stmt_stack[-1].append(value_306)
                                                                            value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                                                                            _stmt_stack[-1].append(value_307)
                                                                            value_308 = _Cell(value_307)
                                                                            _stmt_stack[-1].append(value_308)
                                                                            value_309 = _roots.keep(_Vector([value_308], 1))
                                                                            local_t2p_l295_2000fa4f39_309 = _roots.bind(_Cell(value_309))
                                                                        value_311 = _roots.keep(local_t2p_l295_2000fa4f39_309)
                                                                        value_312 = value_311
                                                                    value_313 = _Cell(value_312)
                                                                    _stmt_stack[-1].append(value_313)
                                                                    value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_300, value_302, value_304, value_313)
                                                                    _stmt_stack[-1].append(value_314)
                                                                    value_315 = value_314
                                                                value_316 = _Cell(value_315)
                                                                _stmt_stack[-1].append(value_316)
                                                                value_317 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_316)
                                                                if value_317:
                                                                    value_319 = local_t2p_l284_dfa7d30a39_144
                                                                    value_320 = _Cell(value_319)
                                                                    _stmt_stack[-1].append(value_320)
                                                                    value_321 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_320)
                                                                    _stmt_stack[-1].append(value_321)
                                                                    value_318 = value_321
                                                                else:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_322 = local_t2p_l284_dfa7d30a39_144
                                                                            value_323 = _Cell(value_322)
                                                                            _stmt_stack[-1].append(value_323)
                                                                            value_324 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_323)
                                                                            _stmt_stack[-1].append(value_324)
                                                                            value_325 = _Cell(value_324)
                                                                            _stmt_stack[-1].append(value_325)
                                                                            value_326 = _roots.keep(_Vector([value_325], 1))
                                                                            local_t2p_l296_e9b6d1fa5b_326 = _roots.bind(_Cell(value_326))
                                                                        value_328 = _roots.keep(local_t2p_l296_e9b6d1fa5b_326)
                                                                        value_329 = value_328
                                                                    value_330 = _Cell(value_329)
                                                                    _stmt_stack[-1].append(value_330)
                                                                    value_331 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_330)
                                                                    _stmt_stack[-1].append(value_331)
                                                                    value_318 = value_331
                                                                value_332 = _Cell(value_318)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                local_t2p_l297_2848b409cc_333 = _roots.bind(_Cell(value_333))
                                                            with _roots.heap.statement_context:
                                                                value_335 = local_t2p_l297_2848b409cc_333.get()
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = _Cell(value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_336, value_337)
                                                                local_t2p_l298_485020c907_338 = value_338
                                                            with _roots.heap.statement_context:
                                                                value_340 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_342 = local_t2p_l298_485020c907_338
                                                                                    value_343 = value_342 >= 0.0
                                                                                    value_344 = value_343
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_344:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_345 = local_t2p_l297_2848b409cc_333.get()
                                                                                            _stmt_stack[-1].append(value_345)
                                                                                            value_346 = _Cell(value_345)
                                                                                            _stmt_stack[-1].append(value_346)
                                                                                            value_347 = local_t2p_l298_485020c907_338
                                                                                            value_348 = _Cell(value_347)
                                                                                            _stmt_stack[-1].append(value_348)
                                                                                            value_349 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_346, value_348)
                                                                                            _stmt_stack[-1].append(value_349)
                                                                                            local_t2p_l299_75376850f1_349 = _roots.bind(_Cell(value_349))
                                                                                        with _roots.heap.statement_context:
                                                                                            value_351 = local_t2p_l299_75376850f1_349.get()
                                                                                            _stmt_stack[-1].append(value_351)
                                                                                            value_352 = _Cell(value_351)
                                                                                            _stmt_stack[-1].append(value_352)
                                                                                            value_353 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_352)
                                                                                            value_354 = value_353
                                                                                            value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
                                                                                            _stmt_stack[-1].append(value_355)
                                                                                            value_356 = _Cell(value_355)
                                                                                            _stmt_stack[-1].append(value_356)
                                                                                            value_357 = "string"
                                                                                            value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                                                                                            _stmt_stack[-1].append(value_358)
                                                                                            value_359 = _Cell(value_358)
                                                                                            _stmt_stack[-1].append(value_359)
                                                                                            value_360 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_356, value_359)
                                                                                            value_361 = not (value_360)
                                                                                            value_362 = value_361
                                                                                            value_363 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_362,))
                                                                                            _stmt_stack[-1].append(value_363)
                                                                                            value_364 = _Cell(value_363)
                                                                                            _stmt_stack[-1].append(value_364)
                                                                                            value_365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_364)
                                                                                            if value_365:
                                                                                                def value_366():
                                                                                                    nonlocal local_t2p_l281_864fd093f5_124, local_t2p_l298_485020c907_338
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_367 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                        _stmt_stack[-1].append(value_367)
                                                                                                        raise _Return(value_367)
                                                                                                value_366()
                                                                                            else:
                                                                                                pass
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_368():
                                                                                                nonlocal local_t2p_l281_864fd093f5_124, local_t2p_l298_485020c907_338
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_369 = local_t2p_l273_599ca134c8_11.get()
                                                                                                        _stmt_stack[-1].append(value_369)
                                                                                                        value_370 = _Cell(value_369)
                                                                                                        _stmt_stack[-1].append(value_370)
                                                                                                        value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                                                                                                        _stmt_stack[-1].append(value_371)
                                                                                                        local_t2p_l300_5837fcac6d_371 = value_371
                                                                                                        _roots.scopes[-1].append(local_t2p_l300_5837fcac6d_371)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_373 = local_t2p_l300_5837fcac6d_371
                                                                                                        value_374 = _Cell(value_373)
                                                                                                        _stmt_stack[-1].append(value_374)
                                                                                                        value_375 = "includes"
                                                                                                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                                                                                                        _stmt_stack[-1].append(value_376)
                                                                                                        value_377 = _Cell(value_376)
                                                                                                        _stmt_stack[-1].append(value_377)
                                                                                                        value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_374, value_377)
                                                                                                        _stmt_stack[-1].append(value_378)
                                                                                                        local_t2p_l301_ffbfeb1fe0_378 = value_378
                                                                                                        _roots.scopes[-1].append(local_t2p_l301_ffbfeb1fe0_378)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_380 = local_t2p_l300_5837fcac6d_371
                                                                                                        value_381 = _Cell(value_380)
                                                                                                        _stmt_stack[-1].append(value_381)
                                                                                                        value_382 = local_t2p_l301_ffbfeb1fe0_378
                                                                                                        value_383 = _Cell(value_382)
                                                                                                        _stmt_stack[-1].append(value_383)
                                                                                                        value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_381, value_383)
                                                                                                        _stmt_stack[-1].append(value_384)
                                                                                                        local_t2p_l302_10e8864d93_384 = value_384
                                                                                                        _roots.scopes[-1].append(local_t2p_l302_10e8864d93_384)
                                                                                                    value_386 = local_t2p_l302_10e8864d93_384
                                                                                                    value_387 = _Cell(value_386)
                                                                                                    _stmt_stack[-1].append(value_387)
                                                                                                    value_388 = local_t2p_l300_5837fcac6d_371
                                                                                                    value_389 = _Cell(value_388)
                                                                                                    _stmt_stack[-1].append(value_389)
                                                                                                    value_390 = local_t2p_l301_ffbfeb1fe0_378
                                                                                                    value_391 = _Cell(value_390)
                                                                                                    _stmt_stack[-1].append(value_391)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_392 = local_t2p_l299_75376850f1_349.get()
                                                                                                            value_393 = _Cell(value_392)
                                                                                                            value_394 = _Vector([value_393], 1)
                                                                                                            local_t2p_l303_3e82642130_394 = _roots.bind(_Cell(value_394))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_396 = _roots.keep(local_t2p_l303_3e82642130_394)
                                                                                                        value_397 = value_396
                                                                                                    value_398 = _Cell(value_397)
                                                                                                    _stmt_stack[-1].append(value_398)
                                                                                                    value_399 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_387, value_389, value_391, value_398)
                                                                                                    _stmt_stack[-1].append(value_399)
                                                                                                    value_400 = value_399
                                                                                                return value_400
                                                                                            value_401 = _roots.keep(value_368())
                                                                                            value_402 = _Cell(value_401)
                                                                                            _stmt_stack[-1].append(value_402)
                                                                                            value_403 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_402)
                                                                                            value_404 = not (value_403)
                                                                                            value_405 = value_404
                                                                                            value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_405,))
                                                                                            _stmt_stack[-1].append(value_406)
                                                                                            value_407 = _Cell(value_406)
                                                                                            _stmt_stack[-1].append(value_407)
                                                                                            value_408 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_407)
                                                                                            if value_408:
                                                                                                def value_409():
                                                                                                    nonlocal local_t2p_l281_864fd093f5_124, local_t2p_l298_485020c907_338
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_410 = local_t2p_l273_599ca134c8_11.get()
                                                                                                                _stmt_stack[-1].append(value_410)
                                                                                                                value_411 = _Cell(value_410)
                                                                                                                _stmt_stack[-1].append(value_411)
                                                                                                                value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                                                                                                                _stmt_stack[-1].append(value_412)
                                                                                                                local_t2p_l304_f7bf752b09_412 = value_412
                                                                                                                _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_412)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_414 = local_t2p_l304_f7bf752b09_412
                                                                                                                value_415 = _Cell(value_414)
                                                                                                                _stmt_stack[-1].append(value_415)
                                                                                                                value_416 = "push"
                                                                                                                value_417 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_416,))
                                                                                                                _stmt_stack[-1].append(value_417)
                                                                                                                value_418 = _Cell(value_417)
                                                                                                                _stmt_stack[-1].append(value_418)
                                                                                                                value_419 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_415, value_418)
                                                                                                                _stmt_stack[-1].append(value_419)
                                                                                                                local_t2p_l305_b60955803d_419 = value_419
                                                                                                                _roots.scopes[-1].append(local_t2p_l305_b60955803d_419)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_421 = local_t2p_l304_f7bf752b09_412
                                                                                                                value_422 = _Cell(value_421)
                                                                                                                _stmt_stack[-1].append(value_422)
                                                                                                                value_423 = local_t2p_l305_b60955803d_419
                                                                                                                value_424 = _Cell(value_423)
                                                                                                                _stmt_stack[-1].append(value_424)
                                                                                                                value_425 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_422, value_424)
                                                                                                                _stmt_stack[-1].append(value_425)
                                                                                                                local_t2p_l306_e215249c92_425 = value_425
                                                                                                                _roots.scopes[-1].append(local_t2p_l306_e215249c92_425)
                                                                                                            value_427 = local_t2p_l306_e215249c92_425
                                                                                                            value_428 = _Cell(value_427)
                                                                                                            _stmt_stack[-1].append(value_428)
                                                                                                            value_429 = local_t2p_l304_f7bf752b09_412
                                                                                                            value_430 = _Cell(value_429)
                                                                                                            _stmt_stack[-1].append(value_430)
                                                                                                            value_431 = local_t2p_l305_b60955803d_419
                                                                                                            value_432 = _Cell(value_431)
                                                                                                            _stmt_stack[-1].append(value_432)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_433 = local_t2p_l299_75376850f1_349.get()
                                                                                                                    value_434 = _Cell(value_433)
                                                                                                                    value_435 = _Vector([value_434], 1)
                                                                                                                    local_t2p_l307_165bfd6498_435 = _roots.bind(_Cell(value_435))
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                value_437 = _roots.keep(local_t2p_l307_165bfd6498_435)
                                                                                                                value_438 = value_437
                                                                                                            value_439 = _Cell(value_438)
                                                                                                            _stmt_stack[-1].append(value_439)
                                                                                                            value_440 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_428, value_430, value_432, value_439)
                                                                                                            _stmt_stack[-1].append(value_440)
                                                                                                            value_441 = value_440
                                                                                                value_409()
                                                                                            else:
                                                                                                pass
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_442 = local_t2p_l297_2848b409cc_333.get()
                                                                                        _stmt_stack[-1].append(value_442)
                                                                                        value_443 = _Cell(value_442)
                                                                                        _stmt_stack[-1].append(value_443)
                                                                                        value_444 = local_t2p_l298_485020c907_338
                                                                                        value_445 = value_444 + 1.0
                                                                                        value_446 = _Cell(value_445)
                                                                                        _stmt_stack[-1].append(value_446)
                                                                                        value_447 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_443, value_446)
                                                                                        local_t2p_l298_485020c907_338 = value_447
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_341:
                                                                        if value_341.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l308_3e54626ab3_447 = _roots.bind(_Cell(value_341.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_449 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_451():
                                                                                                nonlocal local_t2p_l281_864fd093f5_124, local_t2p_l298_485020c907_338
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_452 = local_t2p_l297_2848b409cc_333.get()
                                                                                                    _stmt_stack[-1].append(value_452)
                                                                                                    value_453 = _Cell(value_452)
                                                                                                    _stmt_stack[-1].append(value_453)
                                                                                                    value_454 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_453)
                                                                                            value_451()
                                                                                        except _Thrown as value_450:
                                                                                            if value_450.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l309_1a90556cb8_454 = _roots.bind(_Cell(value_450.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_450:
                                                                                        value_449 = value_450
                                                                                    if not isinstance(value_449, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_449):
                                                                                                pass
                                                                                        except BaseException as value_450:
                                                                                            value_449 = value_450
                                                                                    if value_449 is not None:
                                                                                        raise value_449
                                                                                with _roots.heap.statement_context:
                                                                                    value_456 = local_t2p_l308_3e54626ab3_447.get()
                                                                                    _stmt_stack[-1].append(value_456)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_456, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_341:
                                                                    value_340 = value_341
                                                                if not isinstance(value_340, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_340):
                                                                            with _roots.heap.statement_context:
                                                                                value_457 = local_t2p_l297_2848b409cc_333.get()
                                                                                _stmt_stack[-1].append(value_457)
                                                                                value_458 = _Cell(value_457)
                                                                                _stmt_stack[-1].append(value_458)
                                                                                value_459 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_458)
                                                                    except BaseException as value_341:
                                                                        value_340 = value_341
                                                                if value_340 is not None:
                                                                    raise value_340
                                            value_131()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_460():
                                                nonlocal local_t2p_l281_864fd093f5_124
                                                _stmt_stack.append([])
                                                try:
                                                    value_461 = local_t2p_l280_ccb2842d97_119.get()
                                                    _stmt_stack[-1].append(value_461)
                                                    value_462 = _Cell(value_461)
                                                    _stmt_stack[-1].append(value_462)
                                                    value_463 = local_t2p_l281_864fd093f5_124
                                                    value_464 = value_463 + 1.0
                                                    value_465 = _Cell(value_464)
                                                    _stmt_stack[-1].append(value_465)
                                                    value_466 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_462, value_465)
                                                    local_t2p_l281_864fd093f5_124 = value_466
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_460()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_127:
                                if value_127.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l310_3975a271aa_466 = _roots.bind(_Cell(value_127.value))
                                        with _roots.heap.statement_context:
                                            value_468 = None
                                            try:
                                                try:
                                                    def value_470():
                                                        nonlocal local_t2p_l281_864fd093f5_124
                                                        with _roots.heap.statement_context:
                                                            value_471 = local_t2p_l280_ccb2842d97_119.get()
                                                            _stmt_stack[-1].append(value_471)
                                                            value_472 = _Cell(value_471)
                                                            _stmt_stack[-1].append(value_472)
                                                            value_473 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_472)
                                                    value_470()
                                                except _Thrown as value_469:
                                                    if value_469.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l311_53ad2dc0e0_473 = _roots.bind(_Cell(value_469.value))
                                                    else:
                                                        raise
                                            except BaseException as value_469:
                                                value_468 = value_469
                                            if not isinstance(value_468, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_468):
                                                        pass
                                                except BaseException as value_469:
                                                    value_468 = value_469
                                            if value_468 is not None:
                                                raise value_468
                                        _stmt_stack.append([])
                                        try:
                                            value_475 = local_t2p_l310_3975a271aa_466.get()
                                            _stmt_stack[-1].append(value_475)
                                            raise _Thrown("_exception_e18b50ad06c684", value_475, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_127:
                            value_126 = value_127
                        if not isinstance(value_126, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_126):
                                    _stmt_stack.append([])
                                    try:
                                        value_476 = local_t2p_l280_ccb2842d97_119.get()
                                        _stmt_stack[-1].append(value_476)
                                        value_477 = _Cell(value_476)
                                        _stmt_stack[-1].append(value_477)
                                        value_478 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_477)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_127:
                                value_126 = value_127
                        if value_126 is not None:
                            raise value_126
            _stmt_stack.append([])
            try:
                value_479 = local_t2p_l271_bf8de92c10_3.get()
                _stmt_stack[-1].append(value_479)
                value_480 = _Cell(value_479)
                _stmt_stack[-1].append(value_480)
                value_481 = "anyOf"
                value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
                _stmt_stack[-1].append(value_482)
                value_483 = _Cell(value_482)
                _stmt_stack[-1].append(value_483)
                value_484 = _Cell(True)
                _stmt_stack[-1].append(value_484)
                value_485 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_480, value_483, value_484)
                value_486 = value_485
                value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_486,))
                _stmt_stack[-1].append(value_487)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_488 = local_t2p_l271_bf8de92c10_3.get()
                        local_t2p_l312_ab6f8b126c_488 = value_488
                        _roots.scopes[-1].append(local_t2p_l312_ab6f8b126c_488)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_490 = "type"
                        value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_490,))
                        local_t2p_l313_f74b5ddcdd_491 = value_491
                        _roots.scopes[-1].append(local_t2p_l313_f74b5ddcdd_491)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_493 = local_t2p_l273_599ca134c8_11.get()
                            _stmt_stack[-1].append(value_493)
                            value_494 = _Cell(value_493)
                            _stmt_stack[-1].append(value_494)
                            value_495 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_494)
                            _stmt_stack[-1].append(value_495)
                            value_496 = _Cell(value_495)
                            _stmt_stack[-1].append(value_496)
                            value_497 = _Cell("length")
                            _stmt_stack[-1].append(value_497)
                            value_498 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_496, value_497)
                            _stmt_stack[-1].append(value_498)
                            value_499 = _Cell(value_498)
                            _stmt_stack[-1].append(value_499)
                            value_500 = 1.0
                            value_501 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_500,))
                            _stmt_stack[-1].append(value_501)
                            value_502 = _Cell(value_501)
                            _stmt_stack[-1].append(value_502)
                            value_503 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_499, value_502)
                            value_504 = value_503
                            value_505 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_504,))
                            _stmt_stack[-1].append(value_505)
                            value_506 = _Cell(value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_506)
                            if value_507:
                                value_509 = local_t2p_l273_599ca134c8_11.get()
                                _stmt_stack[-1].append(value_509)
                                value_510 = _Cell(value_509)
                                _stmt_stack[-1].append(value_510)
                                value_511 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_510)
                                _stmt_stack[-1].append(value_511)
                                value_512 = _Cell(value_511)
                                _stmt_stack[-1].append(value_512)
                                value_513 = 0.0
                                value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_513,))
                                _stmt_stack[-1].append(value_514)
                                value_515 = _Cell(value_514)
                                _stmt_stack[-1].append(value_515)
                                value_516 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_512, value_515)
                                _stmt_stack[-1].append(value_516)
                                value_508 = value_516
                            else:
                                value_517 = local_t2p_l273_599ca134c8_11.get()
                                _stmt_stack[-1].append(value_517)
                                value_518 = _Cell(value_517)
                                _stmt_stack[-1].append(value_518)
                                value_519 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_518)
                                _stmt_stack[-1].append(value_519)
                                value_508 = value_519
                            local_t2p_l314_1c638b37ab_519 = value_508
                            _roots.scopes[-1].append(local_t2p_l314_1c638b37ab_519)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_521 = local_t2p_l312_ab6f8b126c_488
                            value_522 = _Cell(value_521)
                            _stmt_stack[-1].append(value_522)
                            value_523 = local_t2p_l313_f74b5ddcdd_491
                            value_524 = _Cell(value_523)
                            _stmt_stack[-1].append(value_524)
                            value_525 = local_t2p_l314_1c638b37ab_519
                            value_526 = _Cell(value_525)
                            _stmt_stack[-1].append(value_526)
                            value_527 = _Cell(True)
                            _stmt_stack[-1].append(value_527)
                            value_528 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_522, value_524, value_526, value_527)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_529 = local_t2p_l314_1c638b37ab_519
                        value_530 = value_529
                    value_531 = _roots.keep(value_530)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_532 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_532)
                raise _Return(value_532)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_907acd20c4 = True
    with state._heap.frame(state, (local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("extra")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l319_55f9447d0a_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l319_55f9447d0a_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l318_9016ab678c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("additionalProperties")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_17 = local_t2p_l319_55f9447d0a_7.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("undefined")
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(True)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_20, value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l320_011cf9de93_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_29 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_29:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l320_011cf9de93_27.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_31)
                                    value_33 = not (value_32)
                                    if value_33:
                                        def value_34():
                                            with _roots.heap.statement_context:
                                                value_35 = local_t2p_l319_55f9447d0a_7.get()
                                                _stmt_stack[-1].append(value_35)
                                                value_36 = _Cell(value_35)
                                                _stmt_stack[-1].append(value_36)
                                                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_36)
                                                _stmt_stack[-1].append(value_37)
                                                value_38 = _Cell(value_37)
                                                _stmt_stack[-1].append(value_38)
                                                value_39 = False
                                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                                                _stmt_stack[-1].append(value_40)
                                                value_41 = _Cell(value_40)
                                                _stmt_stack[-1].append(value_41)
                                                value_42 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_38, value_41)
                                                value_43 = value_42
                                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_43,))
                                                _stmt_stack[-1].append(value_44)
                                                local_t2p_l320_011cf9de93_27.value = value_44
                                        value_34()
                                    else:
                                        def value_45():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_45()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_46 = local_t2p_l320_011cf9de93_27.get()
                                    _stmt_stack[-1].append(value_46)
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                                    value_49 = not (value_48)
                                    if value_49:
                                        def value_50():
                                            with _roots.heap.statement_context:
                                                value_51 = local_t2p_l319_55f9447d0a_7.get()
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                                                _stmt_stack[-1].append(value_53)
                                                value_54 = _Cell(value_53)
                                                _stmt_stack[-1].append(value_54)
                                                value_55 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_54)
                                                value_56 = value_55
                                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                                _stmt_stack[-1].append(value_57)
                                                value_58 = _Cell(value_57)
                                                _stmt_stack[-1].append(value_58)
                                                value_59 = "object"
                                                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                                _stmt_stack[-1].append(value_60)
                                                value_61 = _Cell(value_60)
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_58, value_61)
                                                value_63 = not (value_62)
                                                value_64 = value_63
                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_64,))
                                                _stmt_stack[-1].append(value_65)
                                                local_t2p_l320_011cf9de93_27.value = value_65
                                        value_50()
                                    else:
                                        def value_66():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_66()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l320_011cf9de93_27.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                                    value_70 = not (value_69)
                                    if value_70:
                                        def value_71():
                                            with _roots.heap.statement_context:
                                                value_72 = local_t2p_l319_55f9447d0a_7.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_76)
                                                value_77 = _Cell(value_76)
                                                _stmt_stack[-1].append(value_77)
                                                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_75, value_77)
                                                value_79 = value_78
                                                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                                                _stmt_stack[-1].append(value_80)
                                                local_t2p_l320_011cf9de93_27.value = value_80
                                        value_71()
                                    else:
                                        def value_81():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_81()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_82 = local_t2p_l320_011cf9de93_27.get()
                    _stmt_stack[-1].append(value_82)
                    value_83 = value_82
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                if value_85:
                    try:
                        value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _roots.operands[0].append(value_86)
                        return value_86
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
                        value_87 = _Cell("Object")
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(True)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l321_fbd27d887b_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_91 = local_t2p_l321_fbd27d887b_89
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = "keys"
                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                        _stmt_stack[-1].append(value_94)
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_92, value_95)
                        _stmt_stack[-1].append(value_96)
                        local_t2p_l322_de35ee4485_96 = value_96
                        _roots.scopes[-1].append(local_t2p_l322_de35ee4485_96)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_98 = local_t2p_l321_fbd27d887b_89
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = local_t2p_l322_de35ee4485_96
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_99, value_101)
                        _stmt_stack[-1].append(value_102)
                        local_t2p_l323_ed570822ba_102 = value_102
                        _roots.scopes[-1].append(local_t2p_l323_ed570822ba_102)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_104 = local_t2p_l323_ed570822ba_102
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l321_fbd27d887b_89
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = local_t2p_l322_de35ee4485_96
                    value_109 = _Cell(value_108)
                    _stmt_stack[-1].append(value_109)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = local_t2p_l319_55f9447d0a_7.get()
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _roots.keep(_Vector([value_113], 1))
                            local_t2p_l324_b4cf9a5979_114 = _roots.bind(_Cell(value_114))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_116 = _roots.keep(local_t2p_l324_b4cf9a5979_114)
                        value_117 = value_116
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_105, value_107, value_109, value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = value_119
                value_121 = _Cell(value_120)
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell("length")
                _stmt_stack[-1].append(value_122)
                value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_124)
                if value_125:
                    value_127 = local_t2p_l319_55f9447d0a_7.get()
                    _stmt_stack[-1].append(value_127)
                    value_128 = _Cell(value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                    _stmt_stack[-1].append(value_129)
                    value_126 = value_129
                else:
                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_130)
                    value_126 = value_130
                _roots.operands[0].append(value_126)
                return value_126
            except (_Return, _Thrown) as _stmt_error:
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
                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_131)
                return value_131
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b = False
def fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b(state, local_t2p_l816_7a38bb7514_0, local_t2p_l817_3c945fe32a_1, local_t2p_l818_9c61db4393_2, local_t2p_l819_ac1b72ef0e_3, local_t2p_l820_155c17c366_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b, unit_232313f05355, unit_3d0c4d3b503e, unit_73e301235121, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a8dc44878b = True
    with state._heap.frame(state, (local_t2p_l816_7a38bb7514_0, local_t2p_l817_3c945fe32a_1, local_t2p_l818_9c61db4393_2, local_t2p_l819_ac1b72ef0e_3, local_t2p_l820_155c17c366_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("seen")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l821_1fd1a58e33_8 = value_8
                _roots.scopes[-1].append(local_t2p_l821_1fd1a58e33_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("ref")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l822_2e65f76d5d_12 = value_12
                _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("defId")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l823_f61a35aebc_16 = value_16
                _roots.scopes[-1].append(local_t2p_l823_f61a35aebc_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("schema")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l824_24222d541b_20 = value_20
                _roots.scopes[-1].append(local_t2p_l824_24222d541b_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l820_155c17c366_4.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = 1.0
                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_24,))
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("schema")
                _stmt_stack[-1].append(value_29)
                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("$ref")
                _stmt_stack[-1].append(value_32)
                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_34)
                if value_35:
                    try:
                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_36)
                        return value_36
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
                value_37 = local_t2p_l821_1fd1a58e33_8
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l820_155c17c366_4.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = 1.0
                value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_41,))
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_40, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_38, value_45)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_47 = local_t2p_l816_7a38bb7514_0.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                with _roots.heap.scope_context:
                    try:
                        value_53 = local_t2p_l820_155c17c366_4.get()
                        value_54 = _Cell(value_53)
                        value_55 = _Vector([value_54], 1)
                        local_t2p_l825_ee2860b1a6_55 = _roots.bind(_Cell(value_55))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l825_ee2860b1a6_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("makeURI")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_50, value_52, value_59, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_63)
                _stmt_stack[-1].append(value_64)
                local_t2p_l826_eb84f48600_64 = value_64
                _roots.scopes[-1].append(local_t2p_l826_eb84f48600_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l822_2e65f76d5d_12
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = local_t2p_l826_eb84f48600_64
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell("ref")
                _stmt_stack[-1].append(value_70)
                value_71 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_69, value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_72)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_74 = local_t2p_l823_f61a35aebc_16
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l826_eb84f48600_64
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("defId")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_80)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_82 = local_t2p_l821_1fd1a58e33_8
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_83)
                        _stmt_stack[-1].append(value_84)
                        local_t2p_l827_cb9fe9de61_84 = value_84
                        _roots.scopes[-1].append(local_t2p_l827_cb9fe9de61_84)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_86 = "def"
                        value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                        local_t2p_l828_23cbb029ff_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l828_23cbb029ff_87)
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
                                    value_89 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_89)
                                    local_t2p_l829_99e41982d7_89 = value_89
                                    _roots.scopes[-1].append(local_t2p_l829_99e41982d7_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l829_99e41982d7_89
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l821_1fd1a58e33_8
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("schema")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(value_98)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_92, value_99)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_101 = local_t2p_l829_99e41982d7_89
                                value_102 = value_101
                            local_t2p_l830_503ec3ddf1_102 = value_102
                            _roots.scopes[-1].append(local_t2p_l830_503ec3ddf1_102)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_104 = local_t2p_l827_cb9fe9de61_84
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = local_t2p_l828_23cbb029ff_87
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l830_503ec3ddf1_102
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(True)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_105, value_107, value_109, value_110)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_112 = local_t2p_l830_503ec3ddf1_102
                        value_113 = value_112
                    value_114 = _roots.keep(value_113)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_115 = local_t2p_l823_f61a35aebc_16
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_118)
                if value_119:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l821_1fd1a58e33_8
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                _stmt_stack[-1].append(value_122)
                                local_t2p_l831_ccd751c3fb_122 = value_122
                                _roots.scopes[-1].append(local_t2p_l831_ccd751c3fb_122)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_124 = "defId"
                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                local_t2p_l832_11000a4a39_125 = value_125
                                _roots.scopes[-1].append(local_t2p_l832_11000a4a39_125)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_127 = local_t2p_l823_f61a35aebc_16
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    local_t2p_l833_1647a4a6e9_129 = value_129
                                    _roots.scopes[-1].append(local_t2p_l833_1647a4a6e9_129)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_131 = local_t2p_l831_ccd751c3fb_122
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = local_t2p_l832_11000a4a39_125
                                    value_134 = _Cell(value_133)
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l833_1647a4a6e9_129
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell(True)
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_132, value_134, value_136, value_137)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_139 = local_t2p_l833_1647a4a6e9_129
                                value_140 = value_139
                            value_141 = _roots.keep(value_140)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_142 = local_t2p_l824_24222d541b_20
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = local_t2p_l821_1fd1a58e33_8
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("schema")
                _stmt_stack[-1].append(value_148)
                value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_143, value_150)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_152 = _Cell("key")
                        _stmt_stack[-1].append(value_152)
                        value_153 = _Cell(False)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_152, value_153)
                        _stmt_stack[-1].append(value_154)
                        local_t2p_l834_20f6b72b5c_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l834_20f6b72b5c_154)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_156 = local_t2p_l824_24222d541b_20
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_159)
                        _stmt_stack[-1].append(value_160)
                        local_t2p_l835_11a38ffe53_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l835_11a38ffe53_160)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                            _stmt_stack.append([])
                            try:
                                value_162 = local_t2p_l835_11a38ffe53_160
                                value_163 = _Cell(value_162)
                                _stmt_stack[-1].append(value_163)
                                value_164 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_163)
                                value_165 = value_164
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_165:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_166 = _Cell("key")
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = _Cell(False)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_166, value_167)
                                        _stmt_stack[-1].append(value_168)
                                        local_t2p_l836_70b0063153_168 = value_168
                                        _roots.scopes[-1].append(local_t2p_l836_70b0063153_168)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_170 = local_t2p_l836_70b0063153_168
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = local_t2p_l835_11a38ffe53_160
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_171, value_175)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_177 = local_t2p_l824_24222d541b_20
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = _Cell(value_179)
                                        _stmt_stack[-1].append(value_180)
                                        value_181 = local_t2p_l836_70b0063153_168
                                        value_182 = _Cell(value_181)
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182)
                                        _stmt_stack[-1].append(value_183)
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell(True)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_180, value_184, value_185)
                                        value_187 = value_186
                                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
                                        _stmt_stack[-1].append(value_188)
                                    except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_189 = local_t2p_l824_24222d541b_20
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                        _stmt_stack[-1].append(value_191)
                        local_t2p_l837_b176fe1916_191 = value_191
                        _roots.scopes[-1].append(local_t2p_l837_b176fe1916_191)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_193 = "$ref"
                        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                        local_t2p_l838_d87e7a1018_194 = value_194
                        _roots.scopes[-1].append(local_t2p_l838_d87e7a1018_194)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_196 = local_t2p_l822_2e65f76d5d_12
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                            _stmt_stack[-1].append(value_198)
                            local_t2p_l839_a396722b54_198 = value_198
                            _roots.scopes[-1].append(local_t2p_l839_a396722b54_198)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_200 = local_t2p_l837_b176fe1916_191
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = local_t2p_l838_d87e7a1018_194
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = local_t2p_l839_a396722b54_198
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            value_206 = _Cell(True)
                            _stmt_stack[-1].append(value_206)
                            value_207 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_201, value_203, value_205, value_206)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_208 = local_t2p_l839_a396722b54_198
                        value_209 = value_208
                    value_210 = _roots.keep(value_209)
            except (_Return, _Thrown) as _stmt_error:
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
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_211)
                return value_211
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
