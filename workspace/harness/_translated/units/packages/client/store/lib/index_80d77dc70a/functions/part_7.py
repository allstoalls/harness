# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_shall_e635045f99 = False
def fn_packages_client_store_lib_index_js_shall_e635045f99(state, local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3, local_t2p_l23_70c7383ef8_4):
    "Generated function: fn_packages_client_store_lib_index_js_shall_e635045f99"
    global _linked_fn_packages_client_store_lib_index_js_shall_e635045f99, unit_0512a5b21d7f, unit_232313f05355, unit_4d89f1d7a209, unit_59687d4ca41b, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dd5ac2d3ca7d, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js_shall_e635045f99:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_9 as unit_0512a5b21d7f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_0 as unit_59687d4ca41b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js_shall_e635045f99 = True
    with state._heap.frame(state, (local_t2p_l19_4c1a73dcb3_0, local_t2p_l20_414de710bd_1, local_t2p_l21_5df930dc86_2, local_t2p_l22_ac72df1520_3, local_t2p_l23_70c7383ef8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("tag")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l24_80c640f929_8 = value_8
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("keys")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l25_e68f9c066f_12 = value_12
                _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = _Cell("Object")
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(True)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l26_3953cfda15_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l26_3953cfda15_16
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = "is"
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_19, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l27_bbe1d21ecf_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l26_3953cfda15_16
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = local_t2p_l27_bbe1d21ecf_23
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_26, value_28)
                        _stmt_stack[-1].append(value_29)
                        local_t2p_l28_fa5f01525c_29 = value_29
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_29)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_31 = local_t2p_l28_fa5f01525c_29
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l26_3953cfda15_16
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    value_35 = local_t2p_l27_bbe1d21ecf_23
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    with _roots.heap.scope_context:
                        try:
                            value_37 = local_t2p_l22_ac72df1520_3.get()
                            value_38 = _Cell(value_37)
                            value_39 = local_t2p_l23_70c7383ef8_4.get()
                            value_40 = _Cell(value_39)
                            value_41 = _Vector([value_38, value_40], 2)
                            local_t2p_l29_4c5d1997b2_41 = _roots.bind(_Cell(value_41))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l29_4c5d1997b2_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_32, value_34, value_36, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_48)
                if value_49:
                    try:
                        value_50 = True
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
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
                        value_52 = local_t2p_l22_ac72df1520_3.get()
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = "object"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_57, value_60)
                        value_62 = not (value_61)
                        value_63 = value_62
                        value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_63,))
                        _stmt_stack[-1].append(value_64)
                        local_t2p_l30_f4b3324412_64 = _roots.bind(_Cell(value_64))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_66 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_66:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l30_f4b3324412_64.get()
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                                    value_70 = not (value_69)
                                    if value_70:
                                        def value_71():
                                            with _roots.heap.statement_context:
                                                value_72 = local_t2p_l22_ac72df1520_3.get()
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = _Cell(value_72)
                                                _stmt_stack[-1].append(value_73)
                                                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_74)
                                                value_75 = _Cell(value_74)
                                                _stmt_stack[-1].append(value_75)
                                                value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_73, value_75)
                                                value_77 = value_76
                                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                                                _stmt_stack[-1].append(value_78)
                                                local_t2p_l30_f4b3324412_64.value = value_78
                                        value_71()
                                    else:
                                        def value_79():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_79()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_80 = local_t2p_l30_f4b3324412_64.get()
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                                    value_83 = not (value_82)
                                    if value_83:
                                        def value_84():
                                            with _roots.heap.statement_context:
                                                value_85 = local_t2p_l23_70c7383ef8_4.get()
                                                _stmt_stack[-1].append(value_85)
                                                value_86 = _Cell(value_85)
                                                _stmt_stack[-1].append(value_86)
                                                value_87 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_86)
                                                value_88 = value_87
                                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                                _stmt_stack[-1].append(value_89)
                                                value_90 = _Cell(value_89)
                                                _stmt_stack[-1].append(value_90)
                                                value_91 = "object"
                                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = _Cell(value_92)
                                                _stmt_stack[-1].append(value_93)
                                                value_94 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_90, value_93)
                                                value_95 = not (value_94)
                                                value_96 = value_95
                                                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
                                                _stmt_stack[-1].append(value_97)
                                                local_t2p_l30_f4b3324412_64.value = value_97
                                        value_84()
                                    else:
                                        def value_98():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_98()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l30_f4b3324412_64.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_100)
                                    value_102 = not (value_101)
                                    if value_102:
                                        def value_103():
                                            with _roots.heap.statement_context:
                                                value_104 = local_t2p_l23_70c7383ef8_4.get()
                                                _stmt_stack[-1].append(value_104)
                                                value_105 = _Cell(value_104)
                                                _stmt_stack[-1].append(value_105)
                                                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                _stmt_stack[-1].append(value_106)
                                                value_107 = _Cell(value_106)
                                                _stmt_stack[-1].append(value_107)
                                                value_108 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_105, value_107)
                                                value_109 = value_108
                                                value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_109,))
                                                _stmt_stack[-1].append(value_110)
                                                local_t2p_l30_f4b3324412_64.value = value_110
                                        value_103()
                                    else:
                                        def value_111():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_111()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                    value_112 = local_t2p_l30_f4b3324412_64.get()
                    _stmt_stack[-1].append(value_112)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_114)
                if value_115:
                    try:
                        value_116 = False
                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_116,))
                        _roots.operands[0].append(value_117)
                        return value_117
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
                value_118 = local_t2p_l24_80c640f929_8
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_120 = _Cell("Object")
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(True)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_120, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = _Cell("prototype")
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_123, value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell("toString")
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                        _stmt_stack[-1].append(value_128)
                        local_t2p_l31_c45a39a612_128 = value_128
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_128)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_130 = local_t2p_l31_c45a39a612_128
                        value_131 = _Cell(value_130)
                        _stmt_stack[-1].append(value_131)
                        value_132 = "call"
                        value_133 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_132,))
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(value_133)
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_131, value_134)
                        _stmt_stack[-1].append(value_135)
                        local_t2p_l32_adacdc6612_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l32_adacdc6612_135)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_137 = local_t2p_l31_c45a39a612_128
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = local_t2p_l32_adacdc6612_135
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_138, value_140)
                        _stmt_stack[-1].append(value_141)
                        local_t2p_l33_2273933e52_141 = value_141
                        _roots.scopes[-1].append(local_t2p_l33_2273933e52_141)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_143 = local_t2p_l33_2273933e52_141
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = local_t2p_l31_c45a39a612_128
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = local_t2p_l32_adacdc6612_135
                    value_148 = _Cell(value_147)
                    _stmt_stack[-1].append(value_148)
                    with _roots.heap.scope_context:
                        try:
                            value_149 = local_t2p_l22_ac72df1520_3.get()
                            value_150 = _Cell(value_149)
                            value_151 = _Vector([value_150], 1)
                            local_t2p_l34_ff37ecc8ca_151 = _roots.bind(_Cell(value_151))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_153 = _roots.keep(local_t2p_l34_ff37ecc8ca_151)
                        value_154 = value_153
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_144, value_146, value_148, value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = value_156
                value_158 = _Cell(value_157)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_119, value_158)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_160 = local_t2p_l24_80c640f929_8
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_164 = _Cell("Object")
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell(True)
                        _stmt_stack[-1].append(value_165)
                        value_166 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_164, value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = _Cell(value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell("prototype")
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_167, value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("toString")
                        _stmt_stack[-1].append(value_171)
                        value_172 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_170, value_171)
                        _stmt_stack[-1].append(value_172)
                        local_t2p_l35_b2aa569bbd_172 = value_172
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_172)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_174 = local_t2p_l35_b2aa569bbd_172
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = "call"
                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell(value_177)
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_175, value_178)
                        _stmt_stack[-1].append(value_179)
                        local_t2p_l36_817f2a98e4_179 = value_179
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_179)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_181 = local_t2p_l35_b2aa569bbd_172
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = local_t2p_l36_817f2a98e4_179
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_182, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l37_91a9f6584d_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_187 = local_t2p_l37_91a9f6584d_185
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = local_t2p_l35_b2aa569bbd_172
                    value_190 = _Cell(value_189)
                    _stmt_stack[-1].append(value_190)
                    value_191 = local_t2p_l36_817f2a98e4_179
                    value_192 = _Cell(value_191)
                    _stmt_stack[-1].append(value_192)
                    with _roots.heap.scope_context:
                        try:
                            value_193 = local_t2p_l23_70c7383ef8_4.get()
                            value_194 = _Cell(value_193)
                            value_195 = _Vector([value_194], 1)
                            local_t2p_l38_1ba6fabe56_195 = _roots.bind(_Cell(value_195))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_197 = _roots.keep(local_t2p_l38_1ba6fabe56_195)
                        value_198 = value_197
                    value_199 = _Cell(value_198)
                    _stmt_stack[-1].append(value_199)
                    value_200 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_188, value_190, value_192, value_199)
                    _stmt_stack[-1].append(value_200)
                    value_201 = value_200
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_163, value_202)
                value_204 = value_203
                value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_204,))
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(value_205)
                _stmt_stack[-1].append(value_206)
                value_207 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_206)
                if value_207:
                    _stmt_stack.append([])
                    try:
                        value_208 = local_t2p_l24_80c640f929_8
                        value_209 = _Cell(value_208)
                        _stmt_stack[-1].append(value_209)
                        value_210 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = "[object Map]"
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_212,))
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_211, value_214)
                        value_216 = value_215
                        value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
                        _stmt_stack[-1].append(value_217)
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_218)
                        if value_219:
                            _stmt_stack.append([])
                            try:
                                value_220 = _Cell("packages_client_store_lib_index_js:2299")
                                _stmt_stack[-1].append(value_220)
                                value_221 = _Cell("mapsEqual")
                                _stmt_stack[-1].append(value_221)
                                value_222 = _Cell(2.0)
                                _stmt_stack[-1].append(value_222)
                                value_223 = _Cell("function mapsEqual(a, b) {\n\tif (a.size !== b.size) return false;\n\tfor (const [key, value] of a) if (!b.has(key) || !Object.is(value, b.get(key))) return false;\n\treturn true;\n}")
                                _stmt_stack[-1].append(value_223)
                                value_224 = _Cell(True)
                                _stmt_stack[-1].append(value_224)
                                value_225 = _Cell(True)
                                _stmt_stack[-1].append(value_225)
                                def value_226():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_01394b5731(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_226()
                                    return _Function(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_01394b5731, invoke, clone, state._function_code(unit_59687d4ca41b.fn_packages_client_store_lib_index_js_t2p_c_01394b5731), (state, ))
                                value_227 = _roots.keep(value_226())
                                value_228 = _Cell(value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_220, value_221, value_222, value_223, value_224, value_225, value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = _Cell(value_229)
                                _stmt_stack[-1].append(value_230)
                                value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                with _roots.heap.scope_context:
                                    try:
                                        value_233 = local_t2p_l22_ac72df1520_3.get()
                                        value_234 = _Cell(value_233)
                                        value_235 = local_t2p_l23_70c7383ef8_4.get()
                                        value_236 = _Cell(value_235)
                                        value_237 = _Vector([value_234, value_236], 2)
                                        local_t2p_l39_f5e4bdac94_237 = _roots.bind(_Cell(value_237))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_239 = _roots.keep(local_t2p_l39_f5e4bdac94_237)
                                    value_240 = value_239
                                value_241 = _Cell(value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = _Cell("mapsEqual")
                                _stmt_stack[-1].append(value_242)
                                value_243 = _Cell(True)
                                _stmt_stack[-1].append(value_243)
                                value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_230, value_232, value_241, value_242, value_243)
                                _stmt_stack[-1].append(value_244)
                                _roots.operands[0].append(value_244)
                                return value_244
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_245 = local_t2p_l24_80c640f929_8
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = "[object Set]"
                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_248, value_251)
                        value_253 = value_252
                        value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_253,))
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_255)
                        if value_256:
                            _stmt_stack.append([])
                            try:
                                value_257 = _Cell("packages_client_store_lib_index_js:2475")
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell("setsEqual")
                                _stmt_stack[-1].append(value_258)
                                value_259 = _Cell(2.0)
                                _stmt_stack[-1].append(value_259)
                                value_260 = _Cell("function setsEqual(a, b) {\n\tif (a.size !== b.size) return false;\n\tfor (const value of a) if (!b.has(value)) return false;\n\treturn true;\n}")
                                _stmt_stack[-1].append(value_260)
                                value_261 = _Cell(True)
                                _stmt_stack[-1].append(value_261)
                                value_262 = _Cell(True)
                                _stmt_stack[-1].append(value_262)
                                def value_263():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_75e112c9be(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_263()
                                    return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_75e112c9be, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_c_75e112c9be), (state, ))
                                value_264 = _roots.keep(value_263())
                                value_265 = _Cell(value_264)
                                _stmt_stack[-1].append(value_265)
                                value_266 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_257, value_258, value_259, value_260, value_261, value_262, value_265)
                                _stmt_stack[-1].append(value_266)
                                value_267 = _Cell(value_266)
                                _stmt_stack[-1].append(value_267)
                                value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_268)
                                value_269 = _Cell(value_268)
                                _stmt_stack[-1].append(value_269)
                                with _roots.heap.scope_context:
                                    try:
                                        value_270 = local_t2p_l22_ac72df1520_3.get()
                                        value_271 = _Cell(value_270)
                                        value_272 = local_t2p_l23_70c7383ef8_4.get()
                                        value_273 = _Cell(value_272)
                                        value_274 = _Vector([value_271, value_273], 2)
                                        local_t2p_l40_8779ef86a9_274 = _roots.bind(_Cell(value_274))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_276 = _roots.keep(local_t2p_l40_8779ef86a9_274)
                                    value_277 = value_276
                                value_278 = _Cell(value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell("setsEqual")
                                _stmt_stack[-1].append(value_279)
                                value_280 = _Cell(True)
                                _stmt_stack[-1].append(value_280)
                                value_281 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_267, value_269, value_278, value_279, value_280)
                                _stmt_stack[-1].append(value_281)
                                _roots.operands[0].append(value_281)
                                return value_281
                            except (_Return, _Thrown) as _stmt_error:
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
                value_282 = local_t2p_l25_e68f9c066f_12
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_284 = _Cell("Object")
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(True)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_284, value_285)
                        _stmt_stack[-1].append(value_286)
                        local_t2p_l41_2e65edf862_286 = value_286
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_286)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l41_2e65edf862_286
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = "keys"
                        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_289, value_292)
                        _stmt_stack[-1].append(value_293)
                        local_t2p_l42_cf6373f4d7_293 = value_293
                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_293)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l41_2e65edf862_286
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = local_t2p_l42_cf6373f4d7_293
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_296, value_298)
                        _stmt_stack[-1].append(value_299)
                        local_t2p_l43_afdf41e8b9_299 = value_299
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_299)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_301 = local_t2p_l43_afdf41e8b9_299
                    value_302 = _Cell(value_301)
                    _stmt_stack[-1].append(value_302)
                    value_303 = local_t2p_l41_2e65edf862_286
                    value_304 = _Cell(value_303)
                    _stmt_stack[-1].append(value_304)
                    value_305 = local_t2p_l42_cf6373f4d7_293
                    value_306 = _Cell(value_305)
                    _stmt_stack[-1].append(value_306)
                    with _roots.heap.scope_context:
                        try:
                            value_307 = local_t2p_l22_ac72df1520_3.get()
                            value_308 = _Cell(value_307)
                            value_309 = _Vector([value_308], 1)
                            local_t2p_l44_98e87f3811_309 = _roots.bind(_Cell(value_309))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_311 = _roots.keep(local_t2p_l44_98e87f3811_309)
                        value_312 = value_311
                    value_313 = _Cell(value_312)
                    _stmt_stack[-1].append(value_313)
                    value_314 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_302, value_304, value_306, value_313)
                    _stmt_stack[-1].append(value_314)
                    value_315 = value_314
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_283, value_316)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_318 = local_t2p_l25_e68f9c066f_12
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_319)
                _stmt_stack[-1].append(value_320)
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell("length")
                _stmt_stack[-1].append(value_322)
                value_323 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_321, value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_325 = _Cell("Object")
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(True)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_325, value_326)
                        _stmt_stack[-1].append(value_327)
                        local_t2p_l45_43479e4ff3_327 = value_327
                        _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_327)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_329 = local_t2p_l45_43479e4ff3_327
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = "keys"
                        value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
                        _stmt_stack[-1].append(value_332)
                        value_333 = _Cell(value_332)
                        _stmt_stack[-1].append(value_333)
                        value_334 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_330, value_333)
                        _stmt_stack[-1].append(value_334)
                        local_t2p_l46_1d7e83e9bb_334 = value_334
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_334)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_336 = local_t2p_l45_43479e4ff3_327
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = local_t2p_l46_1d7e83e9bb_334
                        value_339 = _Cell(value_338)
                        _stmt_stack[-1].append(value_339)
                        value_340 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_337, value_339)
                        _stmt_stack[-1].append(value_340)
                        local_t2p_l47_e24738c294_340 = value_340
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_340)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_342 = local_t2p_l47_e24738c294_340
                    value_343 = _Cell(value_342)
                    _stmt_stack[-1].append(value_343)
                    value_344 = local_t2p_l45_43479e4ff3_327
                    value_345 = _Cell(value_344)
                    _stmt_stack[-1].append(value_345)
                    value_346 = local_t2p_l46_1d7e83e9bb_334
                    value_347 = _Cell(value_346)
                    _stmt_stack[-1].append(value_347)
                    with _roots.heap.scope_context:
                        try:
                            value_348 = local_t2p_l23_70c7383ef8_4.get()
                            value_349 = _Cell(value_348)
                            value_350 = _Vector([value_349], 1)
                            local_t2p_l48_6e13c3f6c3_350 = _roots.bind(_Cell(value_350))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_352 = _roots.keep(local_t2p_l48_6e13c3f6c3_350)
                        value_353 = value_352
                    value_354 = _Cell(value_353)
                    _stmt_stack[-1].append(value_354)
                    value_355 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_343, value_345, value_347, value_354)
                    _stmt_stack[-1].append(value_355)
                    value_356 = value_355
                value_357 = _Cell(value_356)
                _stmt_stack[-1].append(value_357)
                value_358 = _Cell("length")
                _stmt_stack[-1].append(value_358)
                value_359 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_357, value_358)
                _stmt_stack[-1].append(value_359)
                value_360 = _Cell(value_359)
                _stmt_stack[-1].append(value_360)
                value_361 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_324, value_360)
                value_362 = not (value_361)
                value_363 = value_362
                value_364 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_363,))
                _stmt_stack[-1].append(value_364)
                value_365 = _Cell(value_364)
                _stmt_stack[-1].append(value_365)
                value_366 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_365)
                if value_366:
                    try:
                        value_367 = False
                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_367,))
                        _roots.operands[0].append(value_368)
                        return value_368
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
                        value_369 = local_t2p_l25_e68f9c066f_12
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_370)
                        _stmt_stack[-1].append(value_371)
                        local_t2p_l49_dfa465f779_371 = value_371
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_371)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_373 = local_t2p_l49_dfa465f779_371
                        value_374 = _Cell(value_373)
                        _stmt_stack[-1].append(value_374)
                        value_375 = "every"
                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_374, value_377)
                        _stmt_stack[-1].append(value_378)
                        local_t2p_l50_a93244f920_378 = value_378
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_378)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_380 = local_t2p_l49_dfa465f779_371
                        value_381 = _Cell(value_380)
                        _stmt_stack[-1].append(value_381)
                        value_382 = local_t2p_l50_a93244f920_378
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_381, value_383)
                        _stmt_stack[-1].append(value_384)
                        local_t2p_l51_495981ac44_384 = value_384
                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_384)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_386 = local_t2p_l51_495981ac44_384
                    value_387 = _Cell(value_386)
                    _stmt_stack[-1].append(value_387)
                    value_388 = local_t2p_l49_dfa465f779_371
                    value_389 = _Cell(value_388)
                    _stmt_stack[-1].append(value_389)
                    value_390 = local_t2p_l50_a93244f920_378
                    value_391 = _Cell(value_390)
                    _stmt_stack[-1].append(value_391)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_392 = _Cell("")
                            _stmt_stack[-1].append(value_392)
                            value_393 = _Cell(1.0)
                            _stmt_stack[-1].append(value_393)
                            value_394 = _Cell("(key) => Object.hasOwn(b, key) && Object.is(Reflect.get(a, key), Reflect.get(b, key))")
                            _stmt_stack[-1].append(value_394)
                            value_395 = _Cell(False)
                            _stmt_stack[-1].append(value_395)
                            value_396 = _Cell(True)
                            _stmt_stack[-1].append(value_396)
                            value_397 = local_t2p_l22_ac72df1520_3.get()
                            _stmt_stack[-1].append(value_397)
                            value_398 = _Cell(value_397)
                            _stmt_stack[-1].append(value_398)
                            value_399 = local_t2p_l23_70c7383ef8_4.get()
                            _stmt_stack[-1].append(value_399)
                            value_400 = _Cell(value_399)
                            _stmt_stack[-1].append(value_400)
                            def value_401(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_402 = capture0.get()
                                    value_403 = _storage._copy_e18b50ad06c684(value_402, True)
                                    value_404 = _Cell(value_403)
                                    value_405 = capture1.get()
                                    value_406 = _storage._copy_e18b50ad06c684(value_405, True)
                                    value_407 = _Cell(value_406)
                                    return value_401(value_404, value_407)
                                return _Function(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815, invoke, clone, state._function_code(unit_0512a5b21d7f.fn_packages_client_store_lib_index_js_t2p_c_f7a1d1f815), (state, capture0, capture1,))
                            value_408 = _roots.keep(value_401(value_398, value_400))
                            value_409 = _Cell(value_408)
                            _stmt_stack[-1].append(value_409)
                            value_410 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_392, value_393, value_394, value_395, value_396, value_409)
                            _stmt_stack[-1].append(value_410)
                            value_411 = _Cell(value_410)
                            _stmt_stack[-1].append(value_411)
                            value_412 = _roots.keep(_Vector([value_411], 1))
                            local_t2p_l52_4223434bf1_412 = _roots.bind(_Cell(value_412))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_414 = _roots.keep(local_t2p_l52_4223434bf1_412)
                        value_415 = value_414
                    value_416 = _Cell(value_415)
                    _stmt_stack[-1].append(value_416)
                    value_417 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_387, value_389, value_391, value_416)
                    _stmt_stack[-1].append(value_417)
                    value_418 = value_417
                _roots.operands[0].append(value_418)
                return value_418
            except (_Return, _Thrown) as _stmt_error:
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
                value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_419)
                return value_419
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7 = False
def fn_packages_client_store_lib_index_js_devFr_7b3607eda7(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3):
    "Generated function: fn_packages_client_store_lib_index_js_devFr_7b3607eda7"
    global _linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_store_lib_index_js_devFr_7b3607eda7 = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l161_56399994a4_3.get()
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5 = False
def fn_packages_client_store_lib_index_js_t2p_m_d0870411f5(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_d0870411f5"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5, unit_014911dcc996, unit_42c03ace01dc, unit_cd8f1bf3f4c0
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5:
        from pcc_npm_immer.units.dist import immer_de4d652390 as unit_014911dcc996
        from pcc_npm_zustand.units.esm import vanilla_70ac10de88 as unit_42c03ace01dc
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn_packages_client_store_lib_index_js_t2p_m_d0870411f5 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_d6a4cfb39f.get()
                value_2 = _Cell(value_1)
                value_3 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
                value_4 = _Cell(value_3)
                value_5 = state.global____npm_cache_packages_77ff974cddf37ce0f2_7ecbc2fbd6.get()
                value_6 = _Cell(value_5)
                value_7 = _Vector([value_2, value_4, value_6], 3)
                local_t2p_l168_b0cb593167_7 = _roots.bind(_Cell(value_7))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_9 = local_t2p_l168_b0cb593167_7
                _roots.operands[0].append(value_9)
                return value_9
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed = False
def fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed"
    global _linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed, unit_5f1acd6a945c, unit_870c0fcb16d1, unit_dd5ac2d3ca7d, unit_fef7d2b06412
    if not _linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_b as unit_870c0fcb16d1
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_3 as unit_dd5ac2d3ca7d
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_2 as unit_fef7d2b06412
        _linked_fn_packages_client_store_lib_index_js_t2p_m_74dee2c1ed = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("createStore")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("zustand/vanilla")
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_m_e5946f0377(state)
                    def clone():
                        return value_3()
                    return _Function(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_m_e5946f0377, invoke, clone, state._function_code(unit_870c0fcb16d1.fn_packages_client_store_lib_index_js_t2p_m_e5946f0377), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_1, value_2, value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("subscribeWithSelector")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("zustand/middleware")
                _stmt_stack[-1].append(value_9)
                def value_10():
                    def invoke():
                        return unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b(state)
                    def clone():
                        return value_10()
                    return _Function(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b, invoke, clone, state._function_code(unit_fef7d2b06412.fn_packages_client_store_lib_index_js_t2p_m_6b754bb38b), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("produce")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("immer")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9(state)
                    def clone():
                        return value_17()
                    return _Function(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9, invoke, clone, state._function_code(unit_dd5ac2d3ca7d.fn_packages_client_store_lib_index_js_t2p_m_d0262b6ab9), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _roots.keep(_Vector([value_7, value_14, value_21], 3))
                local_t2p_l170_ee05324780_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = local_t2p_l170_ee05324780_22
                _roots.operands[0].append(value_24)
                return value_24
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc = False
def fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc, unit_49228ae20139
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_d as unit_49228ae20139
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9e1a64b8cc = True
    with state._heap.frame(state, (local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l213_82c75efeee_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l217_b4ca42f6f8_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l214_0cab2ba1c0_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l215_d22d0faa12_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_49228ae20139.fn_packages_client_store_lib_index_js_t2p_f_821727fef6(state, value_7, value_9, value_11, value_13)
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879 = False
def fn_packages_client_store_lib_index_js_t2p_c_6d837f9879(state, local_t2p_l440_8d797c0d3a_0, local_t2p_l441_8510a59661_1, local_t2p_l442_981916214f_2, local_t2p_l443_7cdff1acde_3, local_t2p_l444_0c7325cf67_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_6d837f9879"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879, unit_530bf66cb1b8, unit_c5fed1039dd5
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_store_lib_index_js_t2p_c_6d837f9879 = True
    with state._heap.frame(state, (local_t2p_l440_8d797c0d3a_0, local_t2p_l441_8510a59661_1, local_t2p_l442_981916214f_2, local_t2p_l443_7cdff1acde_3, local_t2p_l444_0c7325cf67_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l440_8d797c0d3a_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l444_0c7325cf67_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l441_8510a59661_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l442_981916214f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l444_0c7325cf67_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_f_c9ade17d6d(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5 = False
def fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5(state, local_t2p_l500_93817ce5d7_0, local_t2p_l501_1fb8749e80_1, local_t2p_l502_99e128b1e4_2, local_t2p_l503_ed16e6bea3_3, local_t2p_l504_6040cb87d3_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5, unit_c5fed1039dd5, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_5679a2b8a5 = True
    with state._heap.frame(state, (local_t2p_l500_93817ce5d7_0, local_t2p_l501_1fb8749e80_1, local_t2p_l502_99e128b1e4_2, local_t2p_l503_ed16e6bea3_3, local_t2p_l504_6040cb87d3_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l500_93817ce5d7_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l504_6040cb87d3_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l501_1fb8749e80_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l502_99e128b1e4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l504_6040cb87d3_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_baaa87e6d5(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274 = False
def fn_packages_client_store_lib_index_js_t2p_c_9260e7c274(state, local_t2p_l570_031a6232cd_0, local_t2p_l571_1d9b267f7c_1, local_t2p_l572_9c6a68fa26_2, local_t2p_l573_faea95a5e7_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_9260e7c274"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274, unit_a2b21822952d
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_4 as unit_a2b21822952d
        _linked_fn_packages_client_store_lib_index_js_t2p_c_9260e7c274 = True
    with state._heap.frame(state, (local_t2p_l570_031a6232cd_0, local_t2p_l571_1d9b267f7c_1, local_t2p_l572_9c6a68fa26_2, local_t2p_l573_faea95a5e7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l573_faea95a5e7_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l570_031a6232cd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l571_1d9b267f7c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_a2b21822952d.fn_packages_client_store_lib_index_js_t2p_f_8706fbcdbe(state, value_6, value_8, value_10)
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0 = False
def fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0(state, local_t2p_l581_a21ccbd132_0, local_t2p_l582_9d7e92cd4c_1, local_t2p_l583_86a49d153c_2, local_t2p_l584_57f02854f9_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0, unit_c5fed1039dd5
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0 = True
    with state._heap.frame(state, (local_t2p_l581_a21ccbd132_0, local_t2p_l582_9d7e92cd4c_1, local_t2p_l583_86a49d153c_2, local_t2p_l584_57f02854f9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l582_9d7e92cd4c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l584_57f02854f9_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l581_a21ccbd132_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l584_57f02854f9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l584_57f02854f9_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_packages_client_store_lib_index_js_shall_e635045f99(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba = False
def fn_packages_client_store_lib_index_js_t2p_e_233505baba(state):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_e_233505baba"
    global _linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba, unit_8bbb157562b1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_store_lib_index_js_t2p_e_233505baba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("packages_client_store_lib_index_js:1733")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("shallowEqual")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function shallowEqual(a, b) {\n\tif (Object.is(a, b)) return true;\n\tif (typeof a !== \"object\" || a === null || typeof b !== \"object\" || b === null) return false;\n\tconst tag = Object.prototype.toString.call(a);\n\tif (tag === Object.prototype.toString.call(b)) {\n\t\tif (tag === \"[object Map]\") return mapsEqual(a, b);\n\t\tif (tag === \"[object Set]\") return setsEqual(a, b);\n\t}\n\tconst keys = Object.keys(a);\n\tif (keys.length !== Object.keys(b).length) return false;\n\treturn keys.every((key) => Object.hasOwn(b, key) && Object.is(Reflect.get(a, key), Reflect.get(b, key)));\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0, invoke, clone, state._function_code(fn_packages_client_store_lib_index_js_t2p_c_b82789b4f0), (state, ))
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

_linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73 = False
def fn_packages_client_store_lib_index_js____ds_a22ebc8c73(state):
    "Generated function: fn_packages_client_store_lib_index_js____ds_a22ebc8c73"
    global _linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73, unit_fa6768f26563
    if not _linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_lib_index_js____ds_a22ebc8c73 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("__$dsh_client_module_manifest")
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

_linked_fn_packages_client_store_lib_index_js__init_71dfac5a51 = False
def fn_packages_client_store_lib_index_js__init_71dfac5a51(state) -> None:
    "Generated function: fn_packages_client_store_lib_index_js__init_71dfac5a51"
    global _linked_fn_packages_client_store_lib_index_js__init_71dfac5a51, unit_36328be6458a
    if not _linked_fn_packages_client_store_lib_index_js__init_71dfac5a51:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_1 as unit_36328be6458a
        _linked_fn_packages_client_store_lib_index_js__init_71dfac5a51 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_36328be6458a.fn_packages_client_store_lib_index_js__init_e4f05cdf4a(state)
                return value_1
            except (_Return, _Thrown) as _stmt_error:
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
