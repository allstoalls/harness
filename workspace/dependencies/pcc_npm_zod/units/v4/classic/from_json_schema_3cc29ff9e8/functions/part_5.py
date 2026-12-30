# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9941937674(state, local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9941937674"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9941937674 = True
    with state._heap.frame(state, (local_t2p_l17_abcbcd630c_0, local_t2p_l18_8601e4b9fd_1, local_t2p_l19_4c1a73dcb3_2, local_t2p_l20_414de710bd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_5 = local_t2p_l20_414de710bd_3.get()
                                local_t2p_l21_5df930dc86_5 = value_5
                                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_5)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l21_5df930dc86_5
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = "replace"
                                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell(value_10)
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l22_ac72df1520_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l22_ac72df1520_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_14 = local_t2p_l21_5df930dc86_5
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = local_t2p_l22_ac72df1520_12
                                value_17 = _Cell(value_16)
                                _stmt_stack[-1].append(value_17)
                                value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                                _stmt_stack[-1].append(value_18)
                                local_t2p_l23_70c7383ef8_18 = value_18
                                _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_18)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_20 = local_t2p_l23_70c7383ef8_18
                            value_21 = _Cell(value_20)
                            _stmt_stack[-1].append(value_21)
                            value_22 = local_t2p_l21_5df930dc86_5
                            value_23 = _Cell(value_22)
                            _stmt_stack[-1].append(value_23)
                            value_24 = local_t2p_l22_ac72df1520_12
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_26 = _Cell("/~1/g")
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell(value_27)
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = "/"
                                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _roots.keep(_Vector([value_28, value_31], 2))
                                    local_t2p_l24_80c640f929_32 = _roots.bind(_Cell(value_32))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_34 = _roots.keep(local_t2p_l24_80c640f929_32)
                                value_35 = value_34
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = value_37
                        local_t2p_l25_e68f9c066f_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_40 = local_t2p_l25_e68f9c066f_38
                        value_41 = _Cell(value_40)
                        _stmt_stack[-1].append(value_41)
                        value_42 = "replace"
                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_41, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l26_3953cfda15_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_47 = local_t2p_l25_e68f9c066f_38
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = local_t2p_l26_3953cfda15_45
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_48, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l27_bbe1d21ecf_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_53 = local_t2p_l27_bbe1d21ecf_51
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = local_t2p_l25_e68f9c066f_38
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l26_3953cfda15_45
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_59 = _Cell("/~0/g")
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = "~"
                            value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _roots.keep(_Vector([value_61, value_64], 2))
                            local_t2p_l28_fa5f01525c_65 = _roots.bind(_Cell(value_65))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_67 = _roots.keep(local_t2p_l28_fa5f01525c_65)
                        value_68 = value_67
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_54, value_56, value_58, value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = value_70
                _roots.operands[0].append(value_71)
                return value_71
            except (_Return, _Thrown) as _stmt_error:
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
                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_72)
                return value_72
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec(state, local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, local_t2p_l33_2273933e52_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_a5e19b484e82, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_9 as unit_a5e19b484e82
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c84eec18ec = True
    with state._heap.frame(state, (local_t2p_l29_4c5d1997b2_0, local_t2p_l30_f4b3324412_1, local_t2p_l31_c45a39a612_2, local_t2p_l32_adacdc6612_3, local_t2p_l33_2273933e52_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("path")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l34_ff37ecc8ca_8 = value_8
                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = _Cell("defsKey")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l35_b2aa569bbd_12 = value_12
                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_14 = local_t2p_l32_adacdc6612_3.get()
                        local_t2p_l36_817f2a98e4_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_14)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l36_817f2a98e4_14
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = "startsWith"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_17, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l37_91a9f6584d_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l36_817f2a98e4_14
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l37_91a9f6584d_21
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_24, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l38_1ba6fabe56_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l38_1ba6fabe56_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l36_817f2a98e4_14
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    value_33 = local_t2p_l37_91a9f6584d_21
                    value_34 = _Cell(value_33)
                    _stmt_stack[-1].append(value_34)
                    with _roots.heap.scope_context:
                        try:
                            value_35 = "#"
                            value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_35,))
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_37], 1)
                            local_t2p_l39_f5e4bdac94_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l39_f5e4bdac94_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_30, value_32, value_34, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_45)
                value_47 = not (value_46)
                value_48 = value_47
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_48,))
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_50)
                if value_51:
                    _stmt_stack.append([])
                    try:
                        value_52 = _Cell("Error")
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(True)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_52, value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _Cell(value_54)
                        _stmt_stack[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = "External $ref is not supported, only local refs (#/...) are allowed"
                                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                value_58 = _Cell(value_57)
                                value_59 = _Vector([value_58], 1)
                                local_t2p_l40_8779ef86a9_59 = _roots.bind(_Cell(value_59))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_61 = _roots.keep(local_t2p_l40_8779ef86a9_59)
                            value_62 = value_61
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_55, value_63)
                        _stmt_stack[-1].append(value_64)
                        raise _Thrown("_exception_e18b50ad06c684", value_64, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l34_ff37ecc8ca_8
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    try:
                                        value_67 = local_t2p_l32_adacdc6612_3.get()
                                        local_t2p_l41_2e65edf862_67 = value_67
                                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_67)
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    with _roots.heap.statement_context:
                                        value_69 = local_t2p_l41_2e65edf862_67
                                        value_70 = _Cell(value_69)
                                        _stmt_stack[-1].append(value_70)
                                        value_71 = "slice"
                                        value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_71,))
                                        _stmt_stack[-1].append(value_72)
                                        value_73 = _Cell(value_72)
                                        _stmt_stack[-1].append(value_73)
                                        value_74 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_70, value_73)
                                        _stmt_stack[-1].append(value_74)
                                        local_t2p_l42_cf6373f4d7_74 = value_74
                                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_74)
                                    with _roots.heap.statement_context:
                                        value_76 = local_t2p_l41_2e65edf862_67
                                        value_77 = _Cell(value_76)
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = local_t2p_l42_cf6373f4d7_74
                                        value_79 = _Cell(value_78)
                                        _stmt_stack[-1].append(value_79)
                                        value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_77, value_79)
                                        _stmt_stack[-1].append(value_80)
                                        local_t2p_l43_afdf41e8b9_80 = value_80
                                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_80)
                                    value_82 = local_t2p_l43_afdf41e8b9_80
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l41_2e65edf862_67
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = local_t2p_l42_cf6373f4d7_74
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_88 = 1.0
                                            value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_88,))
                                            value_90 = _Cell(value_89)
                                            value_91 = _Vector([value_90], 1)
                                            local_t2p_l44_98e87f3811_91 = _roots.bind(_Cell(value_91))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_93 = _roots.keep(local_t2p_l44_98e87f3811_91)
                                        value_94 = value_93
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_83, value_85, value_87, value_95)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = value_96
                                local_t2p_l45_43479e4ff3_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l45_43479e4ff3_97
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = "split"
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_100, value_103)
                                _stmt_stack[-1].append(value_104)
                                local_t2p_l46_1d7e83e9bb_104 = value_104
                                _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_104)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_106 = local_t2p_l45_43479e4ff3_97
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = local_t2p_l46_1d7e83e9bb_104
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_107, value_109)
                                _stmt_stack[-1].append(value_110)
                                local_t2p_l47_e24738c294_110 = value_110
                                _roots.scopes[-1].append(local_t2p_l47_e24738c294_110)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_112 = local_t2p_l47_e24738c294_110
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = local_t2p_l45_43479e4ff3_97
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = local_t2p_l46_1d7e83e9bb_104
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            with _roots.heap.scope_context:
                                try:
                                    value_118 = "/"
                                    value_119 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_118,))
                                    value_120 = _Cell(value_119)
                                    value_121 = _Vector([value_120], 1)
                                    local_t2p_l48_6e13c3f6c3_121 = _roots.bind(_Cell(value_121))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_123 = _roots.keep(local_t2p_l48_6e13c3f6c3_121)
                                value_124 = value_123
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_113, value_115, value_117, value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = value_126
                        local_t2p_l49_dfa465f779_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_127)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_129 = local_t2p_l49_dfa465f779_127
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = "filter"
                        value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_130, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l50_a93244f920_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_134)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_136 = local_t2p_l49_dfa465f779_127
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l50_a93244f920_134
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_137, value_139)
                        _stmt_stack[-1].append(value_140)
                        local_t2p_l51_495981ac44_140 = value_140
                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_140)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_142 = local_t2p_l51_495981ac44_140
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = local_t2p_l49_dfa465f779_127
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = local_t2p_l50_a93244f920_134
                    value_147 = _Cell(value_146)
                    _stmt_stack[-1].append(value_147)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_148 = _Cell("Boolean")
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(True)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_148, value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = _roots.keep(_Vector([value_151], 1))
                            local_t2p_l52_4223434bf1_152 = _roots.bind(_Cell(value_152))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_154 = _roots.keep(local_t2p_l52_4223434bf1_152)
                        value_155 = value_154
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_143, value_145, value_147, value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = value_157
                value_159 = _Cell(value_158)
                _stmt_stack[-1].append(value_159)
                value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_66, value_159)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_161 = local_t2p_l34_ff37ecc8ca_8
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(value_163)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("length")
                _stmt_stack[-1].append(value_165)
                value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = 0.0
                value_169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_168,))
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_167, value_170)
                value_172 = value_171
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_172,))
                _stmt_stack[-1].append(value_173)
                value_174 = _Cell(value_173)
                _stmt_stack[-1].append(value_174)
                value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_174)
                if value_175:
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l33_2273933e52_4.get()
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("rootSchema")
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                        _stmt_stack[-1].append(value_179)
                        raise _Return(value_179)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_180 = local_t2p_l35_b2aa569bbd_12
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = local_t2p_l33_2273933e52_4.get()
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell("version")
                _stmt_stack[-1].append(value_184)
                value_185 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_183, value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = "draft-2020-12"
                value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_187,))
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell(value_188)
                _stmt_stack[-1].append(value_189)
                value_190 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_186, value_189)
                value_191 = value_190
                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_191,))
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_193)
                if value_194:
                    value_196 = "$defs"
                    value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                    _stmt_stack[-1].append(value_197)
                    value_195 = value_197
                else:
                    value_198 = "definitions"
                    value_199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_198,))
                    _stmt_stack[-1].append(value_199)
                    value_195 = value_199
                value_200 = _Cell(value_195)
                _stmt_stack[-1].append(value_200)
                value_201 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_181, value_200)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_202 = local_t2p_l34_ff37ecc8ca_8
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(value_204)
                _stmt_stack[-1].append(value_205)
                value_206 = 0.0
                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_206,))
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_205, value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(value_209)
                _stmt_stack[-1].append(value_210)
                value_211 = local_t2p_l35_b2aa569bbd_12
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_212)
                _stmt_stack[-1].append(value_213)
                value_214 = _Cell(value_213)
                _stmt_stack[-1].append(value_214)
                value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_210, value_214)
                value_216 = value_215
                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_216,))
                _stmt_stack[-1].append(value_217)
                value_218 = _Cell(value_217)
                _stmt_stack[-1].append(value_218)
                value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_218)
                if value_219:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_220 = _Cell("key")
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(False)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_220, value_221)
                            _stmt_stack[-1].append(value_222)
                            local_t2p_l53_5fc9cb59f5_222 = value_222
                            _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_222)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_224 = local_t2p_l53_5fc9cb59f5_222
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = local_t2p_l34_ff37ecc8ca_8
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = 1.0
                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_230,))
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_229, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell("undefined")
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(True)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_235, value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = _Cell(value_237)
                            _stmt_stack[-1].append(value_238)
                            value_239 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_234, value_238)
                            value_240 = value_239
                            value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_240,))
                            _stmt_stack[-1].append(value_241)
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_242)
                            if value_243:
                                value_245 = _Cell("undefined")
                                _stmt_stack[-1].append(value_245)
                                value_246 = _Cell(True)
                                _stmt_stack[-1].append(value_246)
                                value_247 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_245, value_246)
                                _stmt_stack[-1].append(value_247)
                                value_244 = value_247
                            else:
                                value_248 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:2593")
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell("decodeJSONPointerSegment")
                                _stmt_stack[-1].append(value_249)
                                value_250 = _Cell(1.0)
                                _stmt_stack[-1].append(value_250)
                                value_251 = _Cell("function decodeJSONPointerSegment(segment) {\n    return segment.replace(/~1/g, \"/\").replace(/~0/g, \"~\");\n}")
                                _stmt_stack[-1].append(value_251)
                                value_252 = _Cell(True)
                                _stmt_stack[-1].append(value_252)
                                value_253 = _Cell(True)
                                _stmt_stack[-1].append(value_253)
                                def value_254():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_2864c31520(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_254()
                                    return _Function(unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_2864c31520, invoke, clone, state._function_code(unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_2864c31520), (state, ))
                                value_255 = _roots.keep(value_254())
                                value_256 = _Cell(value_255)
                                _stmt_stack[-1].append(value_256)
                                value_257 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_248, value_249, value_250, value_251, value_252, value_253, value_256)
                                _stmt_stack[-1].append(value_257)
                                value_258 = _Cell(value_257)
                                _stmt_stack[-1].append(value_258)
                                value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_259)
                                value_260 = _Cell(value_259)
                                _stmt_stack[-1].append(value_260)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_261 = local_t2p_l34_ff37ecc8ca_8
                                        value_262 = _Cell(value_261)
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = _Cell(value_263)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = 1.0
                                        value_266 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_265,))
                                        _stmt_stack[-1].append(value_266)
                                        value_267 = _Cell(value_266)
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_264, value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = _Cell(value_268)
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = _roots.keep(_Vector([value_269], 1))
                                        local_t2p_l54_0591951947_270 = _roots.bind(_Cell(value_270))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_272 = _roots.keep(local_t2p_l54_0591951947_270)
                                    value_273 = value_272
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                value_275 = _Cell("decodeJSONPointerSegment")
                                _stmt_stack[-1].append(value_275)
                                value_276 = _Cell(True)
                                _stmt_stack[-1].append(value_276)
                                value_277 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_258, value_260, value_274, value_275, value_276)
                                _stmt_stack[-1].append(value_277)
                                value_244 = value_277
                            value_278 = _Cell(value_244)
                            _stmt_stack[-1].append(value_278)
                            value_279 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_225, value_278)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_280 = local_t2p_l53_5fc9cb59f5_222
                                    value_281 = _Cell(value_280)
                                    _stmt_stack[-1].append(value_281)
                                    value_282 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_281)
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_283)
                                    value_285 = not (value_284)
                                    value_286 = value_285
                                    value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_286,))
                                    _stmt_stack[-1].append(value_287)
                                    local_t2p_l55_88de113ff7_287 = value_287
                                    _roots.scopes[-1].append(local_t2p_l55_88de113ff7_287)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_289 = local_t2p_l55_88de113ff7_287
                                value_290 = _Cell(value_289)
                                _stmt_stack[-1].append(value_290)
                                value_291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_290)
                                if value_291:
                                    value_293 = local_t2p_l55_88de113ff7_287
                                    value_292 = value_293
                                else:
                                    value_294 = local_t2p_l33_2273933e52_4.get()
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = _Cell("defs")
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_295, value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = local_t2p_l53_5fc9cb59f5_222
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = _Cell(value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_298, value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _Cell(value_303)
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_304)
                                    value_306 = not (value_305)
                                    value_307 = value_306
                                    value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_307,))
                                    _stmt_stack[-1].append(value_308)
                                    value_292 = value_308
                                value_309 = _roots.keep(value_292)
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_310)
                            if value_311:
                                _stmt_stack.append([])
                                try:
                                    value_312 = _Cell("Error")
                                    _stmt_stack[-1].append(value_312)
                                    value_313 = _Cell(True)
                                    _stmt_stack[-1].append(value_313)
                                    value_314 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_312, value_313)
                                    _stmt_stack[-1].append(value_314)
                                    value_315 = _Cell(value_314)
                                    _stmt_stack[-1].append(value_315)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_316 = "Reference not found: "
                                            value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                                            _stmt_stack[-1].append(value_317)
                                            value_318 = _Cell(value_317)
                                            _stmt_stack[-1].append(value_318)
                                            value_319 = local_t2p_l32_adacdc6612_3.get()
                                            _stmt_stack[-1].append(value_319)
                                            value_320 = _Cell(value_319)
                                            _stmt_stack[-1].append(value_320)
                                            value_321 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_320)
                                            _stmt_stack[-1].append(value_321)
                                            value_322 = _Cell(value_321)
                                            _stmt_stack[-1].append(value_322)
                                            value_323 = ""
                                            value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                                            _stmt_stack[-1].append(value_324)
                                            value_325 = _Cell(value_324)
                                            _stmt_stack[-1].append(value_325)
                                            value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_322, value_325)
                                            _stmt_stack[-1].append(value_326)
                                            value_327 = _Cell(value_326)
                                            _stmt_stack[-1].append(value_327)
                                            value_328 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_318, value_327)
                                            _stmt_stack[-1].append(value_328)
                                            value_329 = _Cell(value_328)
                                            _stmt_stack[-1].append(value_329)
                                            value_330 = _roots.keep(_Vector([value_329], 1))
                                            local_t2p_l56_3eec12e389_330 = _roots.bind(_Cell(value_330))
                                        value_332 = _roots.keep(local_t2p_l56_3eec12e389_330)
                                        value_333 = value_332
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_315, value_334)
                                    _stmt_stack[-1].append(value_335)
                                    raise _Thrown("_exception_e18b50ad06c684", value_335, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_336 = local_t2p_l33_2273933e52_4.get()
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(value_336)
                            _stmt_stack[-1].append(value_337)
                            value_338 = _Cell("defs")
                            _stmt_stack[-1].append(value_338)
                            value_339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_337, value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = _Cell(value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = local_t2p_l53_5fc9cb59f5_222
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_340, value_344)
                            _stmt_stack[-1].append(value_345)
                            raise _Return(value_345)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_346 = _Cell("Error")
                _stmt_stack[-1].append(value_346)
                value_347 = _Cell(True)
                _stmt_stack[-1].append(value_347)
                value_348 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_346, value_347)
                _stmt_stack[-1].append(value_348)
                value_349 = _Cell(value_348)
                _stmt_stack[-1].append(value_349)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_350 = "Reference not found: "
                        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_350,))
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = local_t2p_l32_adacdc6612_3.get()
                        _stmt_stack[-1].append(value_353)
                        value_354 = _Cell(value_353)
                        _stmt_stack[-1].append(value_354)
                        value_355 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = ""
                        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_356, value_359)
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell(value_360)
                        _stmt_stack[-1].append(value_361)
                        value_362 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_352, value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = _roots.keep(_Vector([value_363], 1))
                        local_t2p_l57_b6d032597d_364 = _roots.bind(_Cell(value_364))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_366 = _roots.keep(local_t2p_l57_b6d032597d_364)
                    value_367 = value_366
                value_368 = _Cell(value_367)
                _stmt_stack[-1].append(value_368)
                value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_349, value_368)
                _stmt_stack[-1].append(value_369)
                raise _Thrown("_exception_e18b50ad06c684", value_369, True)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_370)
                raise _Return(value_370)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf = False
def fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf, unit_3fe9f79533a7
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf:
        from pcc_npm_zod.units.v4.classic import iso_464b8f7965 as unit_3fe9f79533a7
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5146913ddf = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_77a01348fb.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf = False
def fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf(state, local_t2p_l1175_28e549dce9_0, local_t2p_l1176_0132ea759c_1, local_t2p_l1177_430b8f22ad_2, local_t2p_l1178_c094519707_3, local_t2p_l1179_e093c216ba_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf, unit_a5e19b484e82, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_9 as unit_a5e19b484e82
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_31eb4811cf = True
    with state._heap.frame(state, (local_t2p_l1175_28e549dce9_0, local_t2p_l1176_0132ea759c_1, local_t2p_l1177_430b8f22ad_2, local_t2p_l1178_c094519707_3, local_t2p_l1179_e093c216ba_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1175_28e549dce9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1179_e093c216ba_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1176_0132ea759c_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1177_430b8f22ad_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1179_e093c216ba_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1179_e093c216ba_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_726ca5da6a(state, value_7, value_9, value_11, value_13, value_18, value_23)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48(state, local_t2p_l1434_1598aff987_0, local_t2p_l1435_bc94475ec9_1, local_t2p_l1436_130cf73c22_2, local_t2p_l1437_9a268fad33_3, local_t2p_l1438_abc0c0ef06_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48, unit_232313f05355, unit_8bbb157562b1, unit_a30dd35574e2, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_e as unit_a30dd35574e2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd5f329b48 = True
    with state._heap.frame(state, (local_t2p_l1434_1598aff987_0, local_t2p_l1435_bc94475ec9_1, local_t2p_l1436_130cf73c22_2, local_t2p_l1437_9a268fad33_3, local_t2p_l1438_abc0c0ef06_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_classic_from_json_schema_js:32198")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("convertSchema")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(2.0)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("function convertSchema(schema, ctx) {\n    if (typeof schema === \"boolean\") {\n        return schema ? z.any() : z.never();\n    }\n    // Convert base schema first (ignoring composition keywords)\n    let baseSchema = convertBaseSchema(schema, ctx);\n    const hasExplicitType = schema.type || schema.enum !== undefined || schema.const !== undefined;\n    // Process composition keywords LAST (they can appear together)\n    // Handle anyOf - wrap base schema with union\n    if (schema.anyOf && Array.isArray(schema.anyOf)) {\n        const options = schema.anyOf.map((s) => convertSchema(s, ctx));\n        const anyOfUnion = z.union(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, anyOfUnion) : anyOfUnion;\n    }\n    // Handle oneOf - exclusive union (exactly one must match)\n    if (schema.oneOf && Array.isArray(schema.oneOf)) {\n        const options = schema.oneOf.map((s) => convertSchema(s, ctx));\n        const oneOfUnion = z.xor(options);\n        baseSchema = hasExplicitType ? z.intersection(baseSchema, oneOfUnion) : oneOfUnion;\n    }\n    // Handle allOf - wrap base schema with intersection\n    if (schema.allOf && Array.isArray(schema.allOf)) {\n        if (schema.allOf.length === 0) {\n            baseSchema = hasExplicitType ? baseSchema : z.any();\n        }\n        else {\n            let result = hasExplicitType ? baseSchema : convertSchema(schema.allOf[0], ctx);\n            const startIdx = hasExplicitType ? 0 : 1;\n            for (let i = startIdx; i < schema.allOf.length; i++) {\n                result = z.intersection(result, convertSchema(schema.allOf[i], ctx));\n            }\n            baseSchema = result;\n        }\n    }\n    // Handle nullable (OpenAPI 3.0)\n    if (schema.nullable === true && ctx.version === \"openapi-3.0\") {\n        baseSchema = z.nullable(baseSchema);\n    }\n    // Handle readOnly\n    if (schema.readOnly === true) {\n        baseSchema = z.readonly(baseSchema);\n    }\n    // Apply `default` so it wraps the fully-composed schema. This ensures `parse(undefined) -> default` works regardless of which branch of `convertBaseSchema` produced the inner schema (enum/const/not/typed/etc.).\n    if (schema.default !== undefined) {\n        baseSchema = baseSchema.default(schema.default);\n    }\n    // Collect non-description annotation metadata into the user-supplied registry. Description is handled separately below via `.describe()` to preserve the contract that `schema.description` reads from globalRegistry.\n    const extraMeta = {};\n    const coreMetadataKeys = [\"$id\", \"id\", \"$comment\", \"$anchor\", \"$vocabulary\", \"$dynamicRef\", \"$dynamicAnchor\"];\n    for (const key of coreMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    const contentMetadataKeys = [\"contentEncoding\", \"contentMediaType\", \"contentSchema\"];\n    for (const key of contentMetadataKeys) {\n        if (key in schema) {\n            extraMeta[key] = schema[key];\n        }\n    }\n    // `propertyNames` and `contains` are enforced by a guard, which `toJSONSchema` cannot infer, so the original keyword is carried as metadata to keep the round-trip lossless. Only where it was actually applied: on any other type it is inert, and on a `$ref` the metadata would land on the target every reference shares. A carried subschema is copied verbatim while the root `$defs` stay behind, so one holding a `$ref` is dropped rather than emitted as a dangling reference.\n    if (schema.type === \"object\" && schema.$ref === undefined) {\n        if (schema.propertyNames !== undefined && !containsRef(schema.propertyNames)) {\n            extraMeta.propertyNames = schema.propertyNames;\n        }\n        for (const key of [\"minProperties\", \"maxProperties\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    if (schema.type === \"array\" && schema.$ref === undefined) {\n        if (schema.contains !== undefined && !containsRef(schema.contains)) {\n            extraMeta.contains = schema.contains;\n        }\n        for (const key of [\"uniqueItems\", \"minContains\", \"maxContains\"]) {\n            if (schema[key] !== undefined)\n                extraMeta[key] = schema[key];\n        }\n    }\n    for (const key of Object.keys(schema)) {\n        if (!RECOGNIZED_KEYS.has(key)) {\n            assignProp(extraMeta, key, schema[key]);\n        }\n    }\n    if (Object.keys(extraMeta).length > 0) {\n        ctx.registry.add(baseSchema, extraMeta);\n    }\n    // Apply description last. `.describe()` clones the schema and sets `_zod.parent` on the clone, so registry lookups on the returned reference still resolve `extraMeta` via parent inheritance.\n    if (schema.description) {\n        baseSchema = baseSchema.describe(schema.description);\n    }\n    return baseSchema;\n}")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_12()
                    return _Function(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee, invoke, clone, state._function_code(unit_a30dd35574e2.fn____npm_cache_packages_e149b34141797f1bdf_c691fa38ee), (state, ))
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
                        value_19 = local_t2p_l1438_abc0c0ef06_4.get()
                        value_20 = _Cell(value_19)
                        value_21 = local_t2p_l1434_1598aff987_0.get()
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_20, value_22], 2)
                        local_t2p_l1439_1cd52adf1f_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l1439_1cd52adf1f_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("convertSchema")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a = False
def fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a(state, local_t2p_l1459_5bea5bb229_0, local_t2p_l1460_7bb92ece33_1, local_t2p_l1461_aebc4dd60f_2, local_t2p_l1462_2b7c72c32e_3, local_t2p_l1463_1d138152f1_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a, unit_a5e19b484e82, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_9 as unit_a5e19b484e82
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3ca46d912a = True
    with state._heap.frame(state, (local_t2p_l1459_5bea5bb229_0, local_t2p_l1460_7bb92ece33_1, local_t2p_l1461_aebc4dd60f_2, local_t2p_l1462_2b7c72c32e_3, local_t2p_l1463_1d138152f1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1459_5bea5bb229_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1463_1d138152f1_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1460_7bb92ece33_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1461_aebc4dd60f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1463_1d138152f1_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_a5e19b484e82.fn____npm_cache_packages_e149b34141797f1bdf_cfa6f2d640(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1(state, local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1, local_t2p_l1562_371ed14b4b_2, local_t2p_l1563_0b31a137e5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1, unit_84a57eab5fce, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1:
        from pcc_npm_zod.units.v4.classic.from_json_schema_3cc29ff9e8.functions import part_d as unit_84a57eab5fce
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aded7622a1 = True
    with state._heap.frame(state, (local_t2p_l1560_43509ccb20_0, local_t2p_l1561_edcb7472f4_1, local_t2p_l1562_371ed14b4b_2, local_t2p_l1563_0b31a137e5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1561_edcb7472f4_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1563_0b31a137e5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1560_43509ccb20_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1563_0b31a137e5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1563_0b31a137e5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_84a57eab5fce.fn____npm_cache_packages_e149b34141797f1bdf_255ce8d913(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_69eb6173d8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("z")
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
