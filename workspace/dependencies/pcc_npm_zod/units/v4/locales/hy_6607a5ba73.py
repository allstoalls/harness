# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_02017c2180(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f68795f6a73_s7432705f7377697463685f627265616b5f32353938"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_02017c2180._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_02017c2180(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_29970e3577 = False
def fn____npm_cache_packages_e149b34141797f1bdf_29970e3577(state, local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29970e3577"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_29970e3577, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_29970e3577:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_29970e3577 = True
    with state._heap.frame(state, (local_t2p_l1_135d58562b_0, local_t2p_l2_2f5406a576_1, local_t2p_l3_4724bf89c3_2, local_t2p_l4_683efe3e44_3, local_t2p_l5_b0cb50bf84_4, local_t2p_l6_67104717c4_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = _Cell("Math")
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(True)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l7_cf2c831fd4_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l7_cf2c831fd4_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l7_cf2c831fd4_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "abs"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l8_73d7c64049_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l8_73d7c64049_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l7_cf2c831fd4_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l8_73d7c64049_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l9_48b1474cb7_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l9_48b1474cb7_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l9_48b1474cb7_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l7_cf2c831fd4_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l8_73d7c64049_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l4_683efe3e44_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l10_bfb1783f2d_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l10_bfb1783f2d_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = value_37
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = 1.0
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_40,))
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_39, value_42)
                value_44 = value_43
                value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_44,))
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_46)
                if value_47:
                    value_49 = local_t2p_l5_b0cb50bf84_4.get()
                    _stmt_stack[-1].append(value_49)
                    value_48 = value_49
                else:
                    value_50 = local_t2p_l6_67104717c4_5.get()
                    _stmt_stack[-1].append(value_50)
                    value_48 = value_50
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
            try:
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_51)
                return value_51
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04116de2b5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_04116de2b5(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04116de2b5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04116de2b5, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04116de2b5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04116de2b5 = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("vowels")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l15_c11a0aeb31_7 = value_7
                _roots.scopes[-1].append(local_t2p_l15_c11a0aeb31_7)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("lastChar")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l16_0ee134e0ea_11 = value_11
                _roots.scopes[-1].append(local_t2p_l16_0ee134e0ea_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l14_1e0578a88a_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                value_16 = not (value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    try:
                        value_21 = ""
                        value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                        _roots.operands[0].append(value_22)
                        return value_22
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
                value_23 = local_t2p_l15_c11a0aeb31_7
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = "ա"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        value_27 = _Cell(value_26)
                        value_28 = "ե"
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                        value_30 = _Cell(value_29)
                        value_31 = "ը"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        value_33 = _Cell(value_32)
                        value_34 = "ի"
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                        value_36 = _Cell(value_35)
                        value_37 = "ո"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                        value_39 = _Cell(value_38)
                        value_40 = "ու"
                        value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                        value_42 = _Cell(value_41)
                        value_43 = "օ"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        value_45 = _Cell(value_44)
                        value_46 = _Vector([value_27, value_30, value_33, value_36, value_39, value_42, value_45], 7)
                        local_t2p_l17_abcbcd630c_46 = _roots.bind(_Cell(value_46))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_48 = _roots.keep(local_t2p_l17_abcbcd630c_46)
                    value_49 = value_48
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_52)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_54 = local_t2p_l16_0ee134e0ea_11
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l14_1e0578a88a_3.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l14_1e0578a88a_3.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("length")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = 1.0
                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_63,))
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_62, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_57, value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_55, value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_71 = local_t2p_l14_1e0578a88a_3.get()
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l15_c11a0aeb31_7
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l18_8601e4b9fd_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l18_8601e4b9fd_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l18_8601e4b9fd_75
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = "includes"
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_78, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l19_4c1a73dcb3_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l19_4c1a73dcb3_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l18_8601e4b9fd_75
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l19_4c1a73dcb3_82
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_85, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l20_414de710bd_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l20_414de710bd_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l20_414de710bd_88
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = local_t2p_l18_8601e4b9fd_75
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = local_t2p_l19_4c1a73dcb3_82
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_96 = local_t2p_l16_0ee134e0ea_11
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _roots.keep(_Vector([value_99], 1))
                            local_t2p_l21_5df930dc86_100 = _roots.bind(_Cell(value_100))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l21_5df930dc86_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_91, value_93, value_95, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_107)
                if value_108:
                    value_110 = "ն"
                    value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                    _stmt_stack[-1].append(value_111)
                    value_109 = value_111
                else:
                    value_112 = "ը"
                    value_113 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_112,))
                    _stmt_stack[-1].append(value_113)
                    value_109 = value_113
                value_114 = _Cell(value_109)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_72, value_114)
                _stmt_stack[-1].append(value_115)
                _roots.operands[0].append(value_115)
                return value_115
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_53a5de8744.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: {\n            unit: {\n                one: \"նշան\",\n                many: \"նշաններ\",\n            },\n            verb: \"ունենալ\",\n        },\n        file: {\n            unit: {\n                one: \"բայթ\",\n                many: \"բայթեր\",\n            },\n            verb: \"ունենալ\",\n        },\n        array: {\n            unit: {\n                one: \"տարր\",\n                many: \"տարրեր\",\n            },\n            verb: \"ունենալ\",\n        },\n        set: {\n            unit: {\n                one: \"տարր\",\n                many: \"տարրեր\",\n            },\n            verb: \"ունենալ\",\n        },\n        map: {\n            unit: {\n                one: \"տարր\",\n                many: \"տարրեր\",\n            },\n            verb: \"ունենալ\",\n        },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"մուտք\",\n        email: \"էլ. հասցե\",\n        url: \"URL\",\n        emoji: \"էմոջի\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"ISO ամսաթիվ և ժամ\",\n        date: \"ISO ամսաթիվ\",\n        time: \"ISO ժամ\",\n        duration: \"ISO տևողություն\",\n        ipv4: \"IPv4 հասցե\",\n        ipv6: \"IPv6 հասցե\",\n        mac: \"MAC հասցե\",\n        cidrv4: \"IPv4 միջակայք\",\n        cidrv6: \"IPv6 միջակայք\",\n        base64: \"base64 ձևաչափով տող\",\n        base64url: \"base64url ձևաչափով տող\",\n        json_string: \"JSON տող\",\n        e164: \"E.164 համար\",\n        credit_card: \"կրեդիտ քարտի համար\",\n        currency_code: \"արժույթի կոդ\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"մուտք\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        number: \"թիվ\",\n        array: \"զանգված\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Սխալ մուտքագրում․ սպասվում էր instanceof ${issue.expected}, ստացվել է ${received}`;\n                }\n                return `Սխալ մուտքագրում․ սպասվում էր ${expected}, ստացվել է ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Սխալ մուտքագրում․ սպասվում էր ${util.stringifyPrimitive(issue.values[1])}`;\n                return `Սխալ տարբերակ․ սպասվում էր հետևյալներից մեկը՝ ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const maxValue = Number(issue.maximum);\n                    const unit = getArmenianPlural(maxValue, sizing.unit.one, sizing.unit.many);\n                    return `Չափազանց մեծ արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin ?? \"արժեք\")} կունենա ${adj}${issue.maximum.toString()} ${unit}`;\n                }\n                return `Չափազանց մեծ արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin ?? \"արժեք\")} լինի ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const minValue = Number(issue.minimum);\n                    const unit = getArmenianPlural(minValue, sizing.unit.one, sizing.unit.many);\n                    return `Չափազանց փոքր արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin)} կունենա ${adj}${issue.minimum.toString()} ${unit}`;\n                }\n                return `Չափազանց փոքր արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin)} լինի ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Սխալ տող․ պետք է սկսվի \"${_issue.prefix}\"-ով`;\n                if (_issue.format === \"ends_with\")\n                    return `Սխալ տող․ պետք է ավարտվի \"${_issue.suffix}\"-ով`;\n                if (_issue.format === \"includes\")\n                    return `Սխալ տող․ պետք է պարունակի \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Սխալ տող․ պետք է համապատասխանի ${_issue.pattern} ձևաչափին`;\n                return `Սխալ ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Սխալ թիվ․ պետք է բազմապատիկ լինի ${issue.divisor}-ի`;\n            case \"unrecognized_keys\":\n                return `Չճանաչված բանալի${issue.keys.length > 1 ? \"ներ\" : \"\"}. ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Սխալ բանալի ${withDefiniteArticle(issue.origin)}-ում`;\n            case \"invalid_union\":\n                return \"Սխալ մուտքագրում\";\n            case \"invalid_element\":\n                return `Սխալ արժեք ${withDefiniteArticle(issue.origin)}-ում`;\n            default:\n                return `Սխալ մուտքագրում`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_7f4f0cfc65(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_7f4f0cfc65, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_7f4f0cfc65), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_3, value_4, value_5, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d = False
def fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l22_ac72df1520_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l22_ac72df1520_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27a59b4e01 = False
def fn____npm_cache_packages_e149b34141797f1bdf_27a59b4e01(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27a59b4e01"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a59b4e01, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a59b4e01:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27a59b4e01 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleSetEntry_2655___ad1e06fb20(state, value_2)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleLink_10_6092b55bac(state, value_5)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleStart_14678____e20f16cd43(state, value_8)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_51746a24df(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_51746a24df, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_51746a24df), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l23_70c7383ef8_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l23_70c7383ef8_10
                _roots.operands[0].append(value_12)
                return value_12
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_79c7e422bb(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_79c7e422bb"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l24_80c640f929_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l24_80c640f929_1
                _roots.operands[0].append(value_3)
                return value_3
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cb8759206c = False
def fn____npm_cache_packages_e149b34141797f1bdf_cb8759206c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cb8759206c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb8759206c, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb8759206c:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb8759206c = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0906f2fa4e = False
def fn____npm_cache_packages_e149b34141797f1bdf_0906f2fa4e(state, local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, local_t2p_l30_f4b3324412_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0906f2fa4e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0906f2fa4e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0906f2fa4e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0906f2fa4e = True
    with state._heap.frame(state, (local_t2p_l25_e68f9c066f_0, local_t2p_l26_3953cfda15_1, local_t2p_l27_bbe1d21ecf_2, local_t2p_l28_fa5f01525c_3, local_t2p_l29_4c5d1997b2_4, local_t2p_l30_f4b3324412_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l25_e68f9c066f_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l30_f4b3324412_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_10, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l31_c45a39a612_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l31_c45a39a612_13
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_18 = value_17
                    if not value_17:
                        value_19 = local_t2p_l31_c45a39a612_13
                        value_20 = value_19.tag
                        value_21 = value_20 == 1
                        value_18 = value_21
                    if value_18:
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_23)
                        value_22 = value_23
                    else:
                        value_24 = local_t2p_l31_c45a39a612_13
                        value_22 = value_24
                    value_25 = _roots.keep(value_22)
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
            try:
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce = False
def fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce(state, local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, local_t2p_l36_817f2a98e4_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce = True
    with state._heap.frame(state, (local_t2p_l32_adacdc6612_0, local_t2p_l33_2273933e52_1, local_t2p_l34_ff37ecc8ca_2, local_t2p_l35_b2aa569bbd_3, local_t2p_l36_817f2a98e4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l32_adacdc6612_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36_817f2a98e4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l33_2273933e52_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l34_ff37ecc8ca_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l35_b2aa569bbd_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l36_817f2a98e4_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_0906f2fa4e(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l40_8779ef86a9_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l40_8779ef86a9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_04116de2b5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l42_cf6373f4d7_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l44_98e87f3811_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l41_2e65edf862_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l44_98e87f3811_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l44_98e87f3811_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l44_98e87f3811_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = fn____npm_cache_packages_e149b34141797f1bdf_29970e3577(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_49bd3449c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_49bd3449c0(state, local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49bd3449c0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49bd3449c0, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49bd3449c0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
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
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49bd3449c0 = True
    with state._heap.frame(state, (local_t2p_l45_43479e4ff3_0, local_t2p_l46_1d7e83e9bb_1, local_t2p_l47_e24738c294_2, local_t2p_l48_6e13c3f6c3_3, local_t2p_l49_dfa465f779_4, local_t2p_l50_a93244f920_5, local_t2p_l51_495981ac44_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l51_495981ac44_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l52_4223434bf1_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l53_5fc9cb59f5_12 = 11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_14 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l53_5fc9cb59f5_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l52_4223434bf1_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_23()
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
                                    value_24 = local_t2p_l53_5fc9cb59f5_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l52_4223434bf1_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_31()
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
                                    value_32 = local_t2p_l53_5fc9cb59f5_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l52_4223434bf1_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_39()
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
                                    value_40 = local_t2p_l53_5fc9cb59f5_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l52_4223434bf1_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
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
                                    value_48 = local_t2p_l53_5fc9cb59f5_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l52_4223434bf1_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_55()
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
                                    value_56 = local_t2p_l53_5fc9cb59f5_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l52_4223434bf1_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_63()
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
                                    value_64 = local_t2p_l53_5fc9cb59f5_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l52_4223434bf1_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_71()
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
                                    value_72 = local_t2p_l53_5fc9cb59f5_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l52_4223434bf1_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_79()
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
                                    value_80 = local_t2p_l53_5fc9cb59f5_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l52_4223434bf1_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_87()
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
                                    value_88 = local_t2p_l53_5fc9cb59f5_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l52_4223434bf1_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_95()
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
                                    value_96 = local_t2p_l53_5fc9cb59f5_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            try:
                                                local_t2p_l53_5fc9cb59f5_12 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_98()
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
                                    value_99 = local_t2p_l53_5fc9cb59f5_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l54_0591951947_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l54_0591951947_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l55_88de113ff7_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l56_3eec12e389_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l56_3eec12e389_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l54_0591951947_104
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_116 = local_t2p_l47_e24738c294_2.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell(value_120)
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_119, value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                local_t2p_l57_b6d032597d_125 = value_125
                                                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_125)
                                                            value_127 = local_t2p_l57_b6d032597d_125
                                                            value_128 = value_127.tag
                                                            value_129 = value_128 == 0
                                                            value_130 = value_129
                                                            if not value_129:
                                                                value_131 = local_t2p_l57_b6d032597d_125
                                                                value_132 = value_131.tag
                                                                value_133 = value_132 == 1
                                                                value_130 = value_133
                                                            if value_130:
                                                                value_135 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_134 = value_138
                                                            else:
                                                                value_139 = local_t2p_l57_b6d032597d_125
                                                                value_134 = value_139
                                                            value_140 = _roots.keep(value_134)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_141)
                                                    with _roots.heap.statement_context:
                                                        value_143 = local_t2p_l55_88de113ff7_108
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_145 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                local_t2p_l58_6c79e4146d_147 = value_147
                                                                _roots.scopes[-1].append(local_t2p_l58_6c79e4146d_147)
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l58_6c79e4146d_147
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = "parsedType"
                                                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_150, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                local_t2p_l59_1390630493_154 = value_154
                                                                _roots.scopes[-1].append(local_t2p_l59_1390630493_154)
                                                            with _roots.heap.statement_context:
                                                                value_156 = local_t2p_l58_6c79e4146d_147
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = local_t2p_l59_1390630493_154
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_157, value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                local_t2p_l60_9f8a8b22eb_160 = value_160
                                                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_160)
                                                            value_162 = local_t2p_l60_9f8a8b22eb_160
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = local_t2p_l58_6c79e4146d_147
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = local_t2p_l59_1390630493_154
                                                            value_167 = _Cell(value_166)
                                                            _stmt_stack[-1].append(value_167)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_168 = local_t2p_l51_495981ac44_6.get()
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = _Cell(value_168)
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = _Cell("input")
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                                    _stmt_stack[-1].append(value_171)
                                                                    value_172 = _Cell(value_171)
                                                                    _stmt_stack[-1].append(value_172)
                                                                    value_173 = _roots.keep(_Vector([value_172], 1))
                                                                    local_t2p_l61_2f58a2b6a6_173 = _roots.bind(_Cell(value_173))
                                                                value_175 = _roots.keep(local_t2p_l61_2f58a2b6a6_173)
                                                                value_176 = value_175
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_163, value_165, value_167, value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = value_178
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l56_3eec12e389_112
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l47_e24738c294_2.get()
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = local_t2p_l55_88de113ff7_108
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_187, value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                local_t2p_l62_b3013a9588_192 = value_192
                                                                _roots.scopes[-1].append(local_t2p_l62_b3013a9588_192)
                                                            value_194 = local_t2p_l62_b3013a9588_192
                                                            value_195 = value_194.tag
                                                            value_196 = value_195 == 0
                                                            value_197 = value_196
                                                            if not value_196:
                                                                value_198 = local_t2p_l62_b3013a9588_192
                                                                value_199 = value_198.tag
                                                                value_200 = value_199 == 1
                                                                value_197 = value_200
                                                            if value_197:
                                                                value_202 = local_t2p_l55_88de113ff7_108
                                                                value_203 = _Cell(value_202)
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_201 = value_204
                                                            else:
                                                                value_205 = local_t2p_l62_b3013a9588_192
                                                                value_201 = value_205
                                                            value_206 = _roots.keep(value_201)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_207)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_209 = _Cell("/^[A-Z]/")
                                                                _stmt_stack[-1].append(value_209)
                                                                value_210 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_209)
                                                                _stmt_stack[-1].append(value_210)
                                                                local_t2p_l63_db453540ac_210 = value_210
                                                                _roots.scopes[-1].append(local_t2p_l63_db453540ac_210)
                                                            with _roots.heap.statement_context:
                                                                value_212 = local_t2p_l63_db453540ac_210
                                                                value_213 = _Cell(value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = "test"
                                                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = _Cell(value_215)
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_213, value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                local_t2p_l64_adcd6ff785_217 = value_217
                                                                _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_217)
                                                            with _roots.heap.statement_context:
                                                                value_219 = local_t2p_l63_db453540ac_210
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = local_t2p_l64_adcd6ff785_217
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_220, value_222)
                                                                _stmt_stack[-1].append(value_223)
                                                                local_t2p_l65_f9c133897b_223 = value_223
                                                                _roots.scopes[-1].append(local_t2p_l65_f9c133897b_223)
                                                            value_225 = local_t2p_l65_f9c133897b_223
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = local_t2p_l63_db453540ac_210
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = local_t2p_l64_adcd6ff785_217
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_231 = local_t2p_l51_495981ac44_6.get()
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = _Cell("expected")
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = _Cell(value_234)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = _roots.keep(_Vector([value_235], 1))
                                                                    local_t2p_l66_5e235f308e_236 = _roots.bind(_Cell(value_236))
                                                                value_238 = _roots.keep(local_t2p_l66_5e235f308e_236)
                                                                value_239 = value_238
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_226, value_228, value_230, value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = value_241
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                                                        if value_244:
                                                            with _roots.heap.statement_context:
                                                                value_245 = "Սխալ մուտքագրում․ սպասվում էր instanceof "
                                                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell(value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_249, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_247, value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = _Cell(value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = ", ստացվել է "
                                                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = local_t2p_l56_3eec12e389_112
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = _Cell(value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_263)
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = _Cell(value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = ""
                                                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_265, value_268)
                                                                _stmt_stack[-1].append(value_269)
                                                                value_270 = _Cell(value_269)
                                                                _stmt_stack[-1].append(value_270)
                                                                value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_259, value_270)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = _Cell(value_271)
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_256, value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                raise _Return(value_273)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_274 = "Սխալ մուտքագրում․ սպասվում էր "
                                                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = local_t2p_l54_0591951947_104
                                                        value_278 = _Cell(value_277)
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_276, value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = ", ստացվել է "
                                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = local_t2p_l56_3eec12e389_112
                                                        value_289 = _Cell(value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = _Cell(value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = ""
                                                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_293, value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_287, value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_284, value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        raise _Return(value_301)
                                        value_101()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_302 = local_t2p_l53_5fc9cb59f5_12
                                    value_303 = value_302 <= 1
                                    if value_303:
                                        def value_304():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                value_305 = local_t2p_l51_495981ac44_6.get()
                                                _stmt_stack[-1].append(value_305)
                                                value_306 = _Cell(value_305)
                                                _stmt_stack[-1].append(value_306)
                                                value_307 = _Cell("values")
                                                _stmt_stack[-1].append(value_307)
                                                value_308 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_306, value_307)
                                                _stmt_stack[-1].append(value_308)
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = _Cell("length")
                                                _stmt_stack[-1].append(value_310)
                                                value_311 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_309, value_310)
                                                _stmt_stack[-1].append(value_311)
                                                value_312 = _Cell(value_311)
                                                _stmt_stack[-1].append(value_312)
                                                value_313 = 1.0
                                                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_313,))
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = _Cell(value_314)
                                                _stmt_stack[-1].append(value_315)
                                                value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_312, value_315)
                                                value_317 = value_316
                                                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                                                _stmt_stack[-1].append(value_318)
                                                value_319 = _Cell(value_318)
                                                _stmt_stack[-1].append(value_319)
                                                value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_319)
                                                if value_320:
                                                    with _roots.heap.statement_context:
                                                        value_321 = "Սխալ մուտքագրում․ սպասվում էր "
                                                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_324 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_324)
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                value_326 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_325)
                                                                _stmt_stack[-1].append(value_326)
                                                                local_t2p_l67_c324e1f797_326 = value_326
                                                                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_326)
                                                            with _roots.heap.statement_context:
                                                                value_328 = local_t2p_l67_c324e1f797_326
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = "stringifyPrimitive"
                                                                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_329, value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                local_t2p_l68_7c1e8a52bd_333 = value_333
                                                                _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_333)
                                                            with _roots.heap.statement_context:
                                                                value_335 = local_t2p_l67_c324e1f797_326
                                                                value_336 = _Cell(value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = local_t2p_l68_7c1e8a52bd_333
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_336, value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                local_t2p_l69_b7c6e616fa_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l69_b7c6e616fa_339)
                                                            value_341 = local_t2p_l69_b7c6e616fa_339
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = local_t2p_l67_c324e1f797_326
                                                            value_344 = _Cell(value_343)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = local_t2p_l68_7c1e8a52bd_333
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_347 = local_t2p_l51_495981ac44_6.get()
                                                                    _stmt_stack[-1].append(value_347)
                                                                    value_348 = _Cell(value_347)
                                                                    _stmt_stack[-1].append(value_348)
                                                                    value_349 = _Cell("values")
                                                                    _stmt_stack[-1].append(value_349)
                                                                    value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_348, value_349)
                                                                    _stmt_stack[-1].append(value_350)
                                                                    value_351 = _Cell(value_350)
                                                                    _stmt_stack[-1].append(value_351)
                                                                    value_352 = 1.0
                                                                    value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_352,))
                                                                    _stmt_stack[-1].append(value_353)
                                                                    value_354 = _Cell(value_353)
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_351, value_354)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = _Cell(value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    value_357 = _roots.keep(_Vector([value_356], 1))
                                                                    local_t2p_l70_df915044d4_357 = _roots.bind(_Cell(value_357))
                                                                value_359 = _roots.keep(local_t2p_l70_df915044d4_357)
                                                                value_360 = value_359
                                                            value_361 = _Cell(value_360)
                                                            _stmt_stack[-1].append(value_361)
                                                            value_362 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_342, value_344, value_346, value_361)
                                                            _stmt_stack[-1].append(value_362)
                                                            value_363 = value_362
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = ""
                                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_366, value_369)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = _Cell(value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_323, value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        raise _Return(value_372)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_373 = "Սխալ տարբերակ․ սպասվում էր հետևյալներից մեկը՝ "
                                                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = _Cell(value_374)
                                                _stmt_stack[-1].append(value_375)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_376 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        local_t2p_l71_410ee583b3_378 = value_378
                                                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_378)
                                                    with _roots.heap.statement_context:
                                                        value_380 = local_t2p_l71_410ee583b3_378
                                                        value_381 = _Cell(value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = "joinValues"
                                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_381, value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        local_t2p_l72_8a8b358134_385 = value_385
                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_385)
                                                    with _roots.heap.statement_context:
                                                        value_387 = local_t2p_l71_410ee583b3_378
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = local_t2p_l72_8a8b358134_385
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_388, value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        local_t2p_l73_0c46b7f83c_391 = value_391
                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_391)
                                                    value_393 = local_t2p_l73_0c46b7f83c_391
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = local_t2p_l71_410ee583b3_378
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = local_t2p_l72_8a8b358134_385
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_399 = local_t2p_l51_495981ac44_6.get()
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = _Cell("values")
                                                            _stmt_stack[-1].append(value_401)
                                                            value_402 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_400, value_401)
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = _Cell(value_402)
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = "|"
                                                            value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = _Cell(value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = _roots.keep(_Vector([value_403, value_406], 2))
                                                            local_t2p_l74_dfd2936577_407 = _roots.bind(_Cell(value_407))
                                                        value_409 = _roots.keep(local_t2p_l74_dfd2936577_407)
                                                        value_410 = value_409
                                                    value_411 = _Cell(value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_394, value_396, value_398, value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = value_412
                                                value_414 = _Cell(value_413)
                                                _stmt_stack[-1].append(value_414)
                                                value_415 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_414)
                                                _stmt_stack[-1].append(value_415)
                                                value_416 = _Cell(value_415)
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = ""
                                                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                                _stmt_stack[-1].append(value_418)
                                                value_419 = _Cell(value_418)
                                                _stmt_stack[-1].append(value_419)
                                                value_420 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_416, value_419)
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = _Cell(value_420)
                                                _stmt_stack[-1].append(value_421)
                                                value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_375, value_421)
                                                _stmt_stack[-1].append(value_422)
                                                raise _Return(value_422)
                                        value_304()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_423 = local_t2p_l53_5fc9cb59f5_12
                                    value_424 = value_423 <= 2
                                    if value_424:
                                        def value_425():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_426 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell(False)
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_426, value_427)
                                                        _stmt_stack[-1].append(value_428)
                                                        local_t2p_l75_8904cfc5f1_428 = value_428
                                                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_428)
                                                    with _roots.heap.statement_context:
                                                        value_430 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell(False)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_430, value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        local_t2p_l76_7abea40ec6_432 = value_432
                                                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_432)
                                                    with _roots.heap.statement_context:
                                                        value_434 = local_t2p_l75_8904cfc5f1_428
                                                        value_435 = _Cell(value_434)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = local_t2p_l51_495981ac44_6.get()
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = _Cell(value_436)
                                                        _stmt_stack[-1].append(value_437)
                                                        value_438 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_437, value_438)
                                                        _stmt_stack[-1].append(value_439)
                                                        value_440 = _Cell(value_439)
                                                        _stmt_stack[-1].append(value_440)
                                                        value_441 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_440)
                                                        if value_441:
                                                            value_443 = "<="
                                                            value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                                                            _stmt_stack[-1].append(value_444)
                                                            value_442 = value_444
                                                        else:
                                                            value_445 = "<"
                                                            value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                                                            _stmt_stack[-1].append(value_446)
                                                            value_442 = value_446
                                                        value_447 = _Cell(value_442)
                                                        _stmt_stack[-1].append(value_447)
                                                        value_448 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_435, value_447)
                                                    with _roots.heap.statement_context:
                                                        value_449 = local_t2p_l76_7abea40ec6_432
                                                        value_450 = _Cell(value_449)
                                                        _stmt_stack[-1].append(value_450)
                                                        value_451 = local_t2p_l45_43479e4ff3_0.get()
                                                        _stmt_stack[-1].append(value_451)
                                                        value_452 = _Cell(value_451)
                                                        _stmt_stack[-1].append(value_452)
                                                        value_453 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_452)
                                                        _stmt_stack[-1].append(value_453)
                                                        value_454 = _Cell(value_453)
                                                        _stmt_stack[-1].append(value_454)
                                                        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = _Cell(value_455)
                                                        _stmt_stack[-1].append(value_456)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_457 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = _Cell(value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_458, value_459)
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = _Cell(value_460)
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = _roots.keep(_Vector([value_461], 1))
                                                                local_t2p_l77_93acd82ba8_462 = _roots.bind(_Cell(value_462))
                                                            value_464 = _roots.keep(local_t2p_l77_93acd82ba8_462)
                                                            value_465 = value_464
                                                        value_466 = _Cell(value_465)
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = _Cell(True)
                                                        _stmt_stack[-1].append(value_468)
                                                        value_469 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_454, value_456, value_466, value_467, value_468)
                                                        _stmt_stack[-1].append(value_469)
                                                        value_470 = _Cell(value_469)
                                                        _stmt_stack[-1].append(value_470)
                                                        value_471 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_450, value_470)
                                                    with _roots.heap.statement_context:
                                                        value_472 = local_t2p_l76_7abea40ec6_432
                                                        value_473 = _Cell(value_472)
                                                        _stmt_stack[-1].append(value_473)
                                                        value_474 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_473)
                                                        _stmt_stack[-1].append(value_474)
                                                        value_475 = _Cell(value_474)
                                                        _stmt_stack[-1].append(value_475)
                                                        value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_475)
                                                        if value_476:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_477 = _Cell("maxValue")
                                                                    _stmt_stack[-1].append(value_477)
                                                                    value_478 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_478)
                                                                    value_479 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_477, value_478)
                                                                    _stmt_stack[-1].append(value_479)
                                                                    local_t2p_l78_74f2c69a00_479 = value_479
                                                                    _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_479)
                                                                with _roots.heap.statement_context:
                                                                    value_481 = _Cell("unit")
                                                                    _stmt_stack[-1].append(value_481)
                                                                    value_482 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_482)
                                                                    value_483 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_481, value_482)
                                                                    _stmt_stack[-1].append(value_483)
                                                                    local_t2p_l79_e582939d8a_483 = value_483
                                                                    _roots.scopes[-1].append(local_t2p_l79_e582939d8a_483)
                                                                with _roots.heap.statement_context:
                                                                    value_485 = local_t2p_l78_74f2c69a00_479
                                                                    value_486 = _Cell(value_485)
                                                                    _stmt_stack[-1].append(value_486)
                                                                    value_487 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_487)
                                                                    value_488 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_488)
                                                                    value_489 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_487, value_488)
                                                                    _stmt_stack[-1].append(value_489)
                                                                    value_490 = _Cell(value_489)
                                                                    _stmt_stack[-1].append(value_490)
                                                                    value_491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_491)
                                                                    value_492 = _Cell(value_491)
                                                                    _stmt_stack[-1].append(value_492)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_493 = local_t2p_l51_495981ac44_6.get()
                                                                            _stmt_stack[-1].append(value_493)
                                                                            value_494 = _Cell(value_493)
                                                                            _stmt_stack[-1].append(value_494)
                                                                            value_495 = _Cell("maximum")
                                                                            _stmt_stack[-1].append(value_495)
                                                                            value_496 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_494, value_495)
                                                                            _stmt_stack[-1].append(value_496)
                                                                            value_497 = _Cell(value_496)
                                                                            _stmt_stack[-1].append(value_497)
                                                                            value_498 = _roots.keep(_Vector([value_497], 1))
                                                                            local_t2p_l80_57d75c6e32_498 = _roots.bind(_Cell(value_498))
                                                                        value_500 = _roots.keep(local_t2p_l80_57d75c6e32_498)
                                                                        value_501 = value_500
                                                                    value_502 = _Cell(value_501)
                                                                    _stmt_stack[-1].append(value_502)
                                                                    value_503 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_503)
                                                                    value_504 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_504)
                                                                    value_505 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_490, value_492, value_502, value_503, value_504)
                                                                    _stmt_stack[-1].append(value_505)
                                                                    value_506 = _Cell(value_505)
                                                                    _stmt_stack[-1].append(value_506)
                                                                    value_507 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_486, value_506)
                                                                with _roots.heap.statement_context:
                                                                    value_508 = local_t2p_l79_e582939d8a_483
                                                                    value_509 = _Cell(value_508)
                                                                    _stmt_stack[-1].append(value_509)
                                                                    value_510 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:50")
                                                                    _stmt_stack[-1].append(value_510)
                                                                    value_511 = _Cell("getArmenianPlural")
                                                                    _stmt_stack[-1].append(value_511)
                                                                    value_512 = _Cell(3.0)
                                                                    _stmt_stack[-1].append(value_512)
                                                                    value_513 = _Cell("function getArmenianPlural(count, one, many) {\n    return Math.abs(count) === 1 ? one : many;\n}")
                                                                    _stmt_stack[-1].append(value_513)
                                                                    value_514 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_514)
                                                                    value_515 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_515)
                                                                    def value_516():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_516()
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3), (state, ))
                                                                    value_517 = _roots.keep(value_516())
                                                                    value_518 = _Cell(value_517)
                                                                    _stmt_stack[-1].append(value_518)
                                                                    value_519 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_510, value_511, value_512, value_513, value_514, value_515, value_518)
                                                                    _stmt_stack[-1].append(value_519)
                                                                    value_520 = _Cell(value_519)
                                                                    _stmt_stack[-1].append(value_520)
                                                                    value_521 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_521)
                                                                    value_522 = _Cell(value_521)
                                                                    _stmt_stack[-1].append(value_522)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_523 = local_t2p_l78_74f2c69a00_479
                                                                            value_524 = _Cell(value_523)
                                                                            _stmt_stack[-1].append(value_524)
                                                                            value_525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_524)
                                                                            _stmt_stack[-1].append(value_525)
                                                                            value_526 = _Cell(value_525)
                                                                            _stmt_stack[-1].append(value_526)
                                                                            value_527 = local_t2p_l76_7abea40ec6_432
                                                                            value_528 = _Cell(value_527)
                                                                            _stmt_stack[-1].append(value_528)
                                                                            value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_528)
                                                                            _stmt_stack[-1].append(value_529)
                                                                            value_530 = _Cell(value_529)
                                                                            _stmt_stack[-1].append(value_530)
                                                                            value_531 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_531)
                                                                            value_532 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_530, value_531)
                                                                            _stmt_stack[-1].append(value_532)
                                                                            value_533 = _Cell(value_532)
                                                                            _stmt_stack[-1].append(value_533)
                                                                            value_534 = _Cell("one")
                                                                            _stmt_stack[-1].append(value_534)
                                                                            value_535 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_533, value_534)
                                                                            _stmt_stack[-1].append(value_535)
                                                                            value_536 = _Cell(value_535)
                                                                            _stmt_stack[-1].append(value_536)
                                                                            value_537 = local_t2p_l76_7abea40ec6_432
                                                                            value_538 = _Cell(value_537)
                                                                            _stmt_stack[-1].append(value_538)
                                                                            value_539 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_538)
                                                                            _stmt_stack[-1].append(value_539)
                                                                            value_540 = _Cell(value_539)
                                                                            _stmt_stack[-1].append(value_540)
                                                                            value_541 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_541)
                                                                            value_542 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_540, value_541)
                                                                            _stmt_stack[-1].append(value_542)
                                                                            value_543 = _Cell(value_542)
                                                                            _stmt_stack[-1].append(value_543)
                                                                            value_544 = _Cell("many")
                                                                            _stmt_stack[-1].append(value_544)
                                                                            value_545 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_543, value_544)
                                                                            _stmt_stack[-1].append(value_545)
                                                                            value_546 = _Cell(value_545)
                                                                            _stmt_stack[-1].append(value_546)
                                                                            value_547 = _roots.keep(_Vector([value_526, value_536, value_546], 3))
                                                                            local_t2p_l81_ac80d6242e_547 = _roots.bind(_Cell(value_547))
                                                                        value_549 = _roots.keep(local_t2p_l81_ac80d6242e_547)
                                                                        value_550 = value_549
                                                                    value_551 = _Cell(value_550)
                                                                    _stmt_stack[-1].append(value_551)
                                                                    value_552 = _Cell("getArmenianPlural")
                                                                    _stmt_stack[-1].append(value_552)
                                                                    value_553 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_553)
                                                                    value_554 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_520, value_522, value_551, value_552, value_553)
                                                                    _stmt_stack[-1].append(value_554)
                                                                    value_555 = _Cell(value_554)
                                                                    _stmt_stack[-1].append(value_555)
                                                                    value_556 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_509, value_555)
                                                                with _roots.heap.statement_context:
                                                                    value_557 = "Չափազանց մեծ արժեք․ սպասվում է, որ "
                                                                    value_558 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_557,))
                                                                    _stmt_stack[-1].append(value_558)
                                                                    value_559 = _Cell(value_558)
                                                                    _stmt_stack[-1].append(value_559)
                                                                    value_560 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:146")
                                                                    _stmt_stack[-1].append(value_560)
                                                                    value_561 = _Cell("withDefiniteArticle")
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_562)
                                                                    value_563 = _Cell("function withDefiniteArticle(word) {\n    if (!word)\n        return \"\";\n    const vowels = [\"ա\", \"ե\", \"ը\", \"ի\", \"ո\", \"ու\", \"օ\"];\n    const lastChar = word[word.length - 1];\n    return word + (vowels.includes(lastChar) ? \"ն\" : \"ը\");\n}")
                                                                    _stmt_stack[-1].append(value_563)
                                                                    value_564 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_564)
                                                                    value_565 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_565)
                                                                    def value_566():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_566()
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8), (state, ))
                                                                    value_567 = _roots.keep(value_566())
                                                                    value_568 = _Cell(value_567)
                                                                    _stmt_stack[-1].append(value_568)
                                                                    value_569 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_560, value_561, value_562, value_563, value_564, value_565, value_568)
                                                                    _stmt_stack[-1].append(value_569)
                                                                    value_570 = _Cell(value_569)
                                                                    _stmt_stack[-1].append(value_570)
                                                                    value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_571)
                                                                    value_572 = _Cell(value_571)
                                                                    _stmt_stack[-1].append(value_572)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_573 = local_t2p_l51_495981ac44_6.get()
                                                                                    _stmt_stack[-1].append(value_573)
                                                                                    value_574 = _Cell(value_573)
                                                                                    _stmt_stack[-1].append(value_574)
                                                                                    value_575 = _Cell("origin")
                                                                                    _stmt_stack[-1].append(value_575)
                                                                                    value_576 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_574, value_575)
                                                                                    _stmt_stack[-1].append(value_576)
                                                                                    local_t2p_l82_620cd159b2_576 = value_576
                                                                                    _roots.scopes[-1].append(local_t2p_l82_620cd159b2_576)
                                                                                value_578 = local_t2p_l82_620cd159b2_576
                                                                                value_579 = value_578.tag
                                                                                value_580 = value_579 == 0
                                                                                value_581 = value_580
                                                                                if not value_580:
                                                                                    value_582 = local_t2p_l82_620cd159b2_576
                                                                                    value_583 = value_582.tag
                                                                                    value_584 = value_583 == 1
                                                                                    value_581 = value_584
                                                                                if value_581:
                                                                                    value_586 = "արժեք"
                                                                                    value_587 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_586,))
                                                                                    _stmt_stack[-1].append(value_587)
                                                                                    value_585 = value_587
                                                                                else:
                                                                                    value_588 = local_t2p_l82_620cd159b2_576
                                                                                    value_585 = value_588
                                                                                value_589 = _roots.keep(value_585)
                                                                            value_590 = _Cell(value_589)
                                                                            _stmt_stack[-1].append(value_590)
                                                                            value_591 = _roots.keep(_Vector([value_590], 1))
                                                                            local_t2p_l83_8862fa430a_591 = _roots.bind(_Cell(value_591))
                                                                        value_593 = _roots.keep(local_t2p_l83_8862fa430a_591)
                                                                        value_594 = value_593
                                                                    value_595 = _Cell(value_594)
                                                                    _stmt_stack[-1].append(value_595)
                                                                    value_596 = _Cell("withDefiniteArticle")
                                                                    _stmt_stack[-1].append(value_596)
                                                                    value_597 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_597)
                                                                    value_598 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_570, value_572, value_595, value_596, value_597)
                                                                    _stmt_stack[-1].append(value_598)
                                                                    value_599 = _Cell(value_598)
                                                                    _stmt_stack[-1].append(value_599)
                                                                    value_600 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_599)
                                                                    _stmt_stack[-1].append(value_600)
                                                                    value_601 = _Cell(value_600)
                                                                    _stmt_stack[-1].append(value_601)
                                                                    value_602 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_559, value_601)
                                                                    _stmt_stack[-1].append(value_602)
                                                                    value_603 = _Cell(value_602)
                                                                    _stmt_stack[-1].append(value_603)
                                                                    value_604 = " կունենա "
                                                                    value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
                                                                    _stmt_stack[-1].append(value_605)
                                                                    value_606 = _Cell(value_605)
                                                                    _stmt_stack[-1].append(value_606)
                                                                    value_607 = local_t2p_l75_8904cfc5f1_428
                                                                    value_608 = _Cell(value_607)
                                                                    _stmt_stack[-1].append(value_608)
                                                                    value_609 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_608)
                                                                    _stmt_stack[-1].append(value_609)
                                                                    value_610 = _Cell(value_609)
                                                                    _stmt_stack[-1].append(value_610)
                                                                    value_611 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_610)
                                                                    _stmt_stack[-1].append(value_611)
                                                                    value_612 = _Cell(value_611)
                                                                    _stmt_stack[-1].append(value_612)
                                                                    value_613 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_606, value_612)
                                                                    _stmt_stack[-1].append(value_613)
                                                                    value_614 = _Cell(value_613)
                                                                    _stmt_stack[-1].append(value_614)
                                                                    value_615 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_603, value_614)
                                                                    _stmt_stack[-1].append(value_615)
                                                                    value_616 = _Cell(value_615)
                                                                    _stmt_stack[-1].append(value_616)
                                                                    value_617 = ""
                                                                    value_618 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_617,))
                                                                    _stmt_stack[-1].append(value_618)
                                                                    value_619 = _Cell(value_618)
                                                                    _stmt_stack[-1].append(value_619)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_620 = local_t2p_l51_495981ac44_6.get()
                                                                            _stmt_stack[-1].append(value_620)
                                                                            value_621 = _Cell(value_620)
                                                                            _stmt_stack[-1].append(value_621)
                                                                            value_622 = _Cell("maximum")
                                                                            _stmt_stack[-1].append(value_622)
                                                                            value_623 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_621, value_622)
                                                                            _stmt_stack[-1].append(value_623)
                                                                            local_t2p_l84_b80febd6a6_623 = value_623
                                                                            _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_623)
                                                                        with _roots.heap.statement_context:
                                                                            value_625 = local_t2p_l84_b80febd6a6_623
                                                                            value_626 = _Cell(value_625)
                                                                            _stmt_stack[-1].append(value_626)
                                                                            value_627 = "toString"
                                                                            value_628 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_627,))
                                                                            _stmt_stack[-1].append(value_628)
                                                                            value_629 = _Cell(value_628)
                                                                            _stmt_stack[-1].append(value_629)
                                                                            value_630 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_626, value_629)
                                                                            _stmt_stack[-1].append(value_630)
                                                                            local_t2p_l85_d19e62c43f_630 = value_630
                                                                            _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_630)
                                                                        with _roots.heap.statement_context:
                                                                            value_632 = local_t2p_l84_b80febd6a6_623
                                                                            value_633 = _Cell(value_632)
                                                                            _stmt_stack[-1].append(value_633)
                                                                            value_634 = local_t2p_l85_d19e62c43f_630
                                                                            value_635 = _Cell(value_634)
                                                                            _stmt_stack[-1].append(value_635)
                                                                            value_636 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_633, value_635)
                                                                            _stmt_stack[-1].append(value_636)
                                                                            local_t2p_l86_e42fdd540d_636 = value_636
                                                                            _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_636)
                                                                        value_638 = local_t2p_l86_e42fdd540d_636
                                                                        value_639 = _Cell(value_638)
                                                                        _stmt_stack[-1].append(value_639)
                                                                        value_640 = local_t2p_l84_b80febd6a6_623
                                                                        value_641 = _Cell(value_640)
                                                                        _stmt_stack[-1].append(value_641)
                                                                        value_642 = local_t2p_l85_d19e62c43f_630
                                                                        value_643 = _Cell(value_642)
                                                                        _stmt_stack[-1].append(value_643)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_644 = _Vector([], 0)
                                                                                local_t2p_l87_b8501ed3b0_644 = _roots.bind(_Cell(value_644))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_646 = _roots.keep(local_t2p_l87_b8501ed3b0_644)
                                                                            value_647 = value_646
                                                                        value_648 = _Cell(value_647)
                                                                        _stmt_stack[-1].append(value_648)
                                                                        value_649 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_639, value_641, value_643, value_648)
                                                                        _stmt_stack[-1].append(value_649)
                                                                        value_650 = value_649
                                                                    value_651 = _Cell(value_650)
                                                                    _stmt_stack[-1].append(value_651)
                                                                    value_652 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_651)
                                                                    _stmt_stack[-1].append(value_652)
                                                                    value_653 = _Cell(value_652)
                                                                    _stmt_stack[-1].append(value_653)
                                                                    value_654 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_619, value_653)
                                                                    _stmt_stack[-1].append(value_654)
                                                                    value_655 = _Cell(value_654)
                                                                    _stmt_stack[-1].append(value_655)
                                                                    value_656 = " "
                                                                    value_657 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_656,))
                                                                    _stmt_stack[-1].append(value_657)
                                                                    value_658 = _Cell(value_657)
                                                                    _stmt_stack[-1].append(value_658)
                                                                    value_659 = local_t2p_l79_e582939d8a_483
                                                                    value_660 = _Cell(value_659)
                                                                    _stmt_stack[-1].append(value_660)
                                                                    value_661 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_660)
                                                                    _stmt_stack[-1].append(value_661)
                                                                    value_662 = _Cell(value_661)
                                                                    _stmt_stack[-1].append(value_662)
                                                                    value_663 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_662)
                                                                    _stmt_stack[-1].append(value_663)
                                                                    value_664 = _Cell(value_663)
                                                                    _stmt_stack[-1].append(value_664)
                                                                    value_665 = ""
                                                                    value_666 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_665,))
                                                                    _stmt_stack[-1].append(value_666)
                                                                    value_667 = _Cell(value_666)
                                                                    _stmt_stack[-1].append(value_667)
                                                                    value_668 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_664, value_667)
                                                                    _stmt_stack[-1].append(value_668)
                                                                    value_669 = _Cell(value_668)
                                                                    _stmt_stack[-1].append(value_669)
                                                                    value_670 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_658, value_669)
                                                                    _stmt_stack[-1].append(value_670)
                                                                    value_671 = _Cell(value_670)
                                                                    _stmt_stack[-1].append(value_671)
                                                                    value_672 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_655, value_671)
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = _Cell(value_672)
                                                                    _stmt_stack[-1].append(value_673)
                                                                    value_674 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_616, value_673)
                                                                    _stmt_stack[-1].append(value_674)
                                                                    raise _Return(value_674)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_675 = "Չափազանց մեծ արժեք․ սպասվում է, որ "
                                                        value_676 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_675,))
                                                        _stmt_stack[-1].append(value_676)
                                                        value_677 = _Cell(value_676)
                                                        _stmt_stack[-1].append(value_677)
                                                        value_678 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:146")
                                                        _stmt_stack[-1].append(value_678)
                                                        value_679 = _Cell("withDefiniteArticle")
                                                        _stmt_stack[-1].append(value_679)
                                                        value_680 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_680)
                                                        value_681 = _Cell("function withDefiniteArticle(word) {\n    if (!word)\n        return \"\";\n    const vowels = [\"ա\", \"ե\", \"ը\", \"ի\", \"ո\", \"ու\", \"օ\"];\n    const lastChar = word[word.length - 1];\n    return word + (vowels.includes(lastChar) ? \"ն\" : \"ը\");\n}")
                                                        _stmt_stack[-1].append(value_681)
                                                        value_682 = _Cell(True)
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = _Cell(True)
                                                        _stmt_stack[-1].append(value_683)
                                                        def value_684():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_684()
                                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8), (state, ))
                                                        value_685 = _roots.keep(value_684())
                                                        value_686 = _Cell(value_685)
                                                        _stmt_stack[-1].append(value_686)
                                                        value_687 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_678, value_679, value_680, value_681, value_682, value_683, value_686)
                                                        _stmt_stack[-1].append(value_687)
                                                        value_688 = _Cell(value_687)
                                                        _stmt_stack[-1].append(value_688)
                                                        value_689 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_689)
                                                        value_690 = _Cell(value_689)
                                                        _stmt_stack[-1].append(value_690)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_691 = local_t2p_l51_495981ac44_6.get()
                                                                        _stmt_stack[-1].append(value_691)
                                                                        value_692 = _Cell(value_691)
                                                                        _stmt_stack[-1].append(value_692)
                                                                        value_693 = _Cell("origin")
                                                                        _stmt_stack[-1].append(value_693)
                                                                        value_694 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_692, value_693)
                                                                        _stmt_stack[-1].append(value_694)
                                                                        local_t2p_l88_53a4f681e3_694 = value_694
                                                                        _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_694)
                                                                    value_696 = local_t2p_l88_53a4f681e3_694
                                                                    value_697 = value_696.tag
                                                                    value_698 = value_697 == 0
                                                                    value_699 = value_698
                                                                    if not value_698:
                                                                        value_700 = local_t2p_l88_53a4f681e3_694
                                                                        value_701 = value_700.tag
                                                                        value_702 = value_701 == 1
                                                                        value_699 = value_702
                                                                    if value_699:
                                                                        value_704 = "արժեք"
                                                                        value_705 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_704,))
                                                                        _stmt_stack[-1].append(value_705)
                                                                        value_703 = value_705
                                                                    else:
                                                                        value_706 = local_t2p_l88_53a4f681e3_694
                                                                        value_703 = value_706
                                                                    value_707 = _roots.keep(value_703)
                                                                value_708 = _Cell(value_707)
                                                                _stmt_stack[-1].append(value_708)
                                                                value_709 = _roots.keep(_Vector([value_708], 1))
                                                                local_t2p_l89_8ab40717a2_709 = _roots.bind(_Cell(value_709))
                                                            value_711 = _roots.keep(local_t2p_l89_8ab40717a2_709)
                                                            value_712 = value_711
                                                        value_713 = _Cell(value_712)
                                                        _stmt_stack[-1].append(value_713)
                                                        value_714 = _Cell("withDefiniteArticle")
                                                        _stmt_stack[-1].append(value_714)
                                                        value_715 = _Cell(True)
                                                        _stmt_stack[-1].append(value_715)
                                                        value_716 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_688, value_690, value_713, value_714, value_715)
                                                        _stmt_stack[-1].append(value_716)
                                                        value_717 = _Cell(value_716)
                                                        _stmt_stack[-1].append(value_717)
                                                        value_718 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_717)
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = _Cell(value_718)
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = " լինի "
                                                        value_721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_720,))
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = _Cell(value_721)
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_719, value_722)
                                                        _stmt_stack[-1].append(value_723)
                                                        value_724 = _Cell(value_723)
                                                        _stmt_stack[-1].append(value_724)
                                                        value_725 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_677, value_724)
                                                        _stmt_stack[-1].append(value_725)
                                                        value_726 = _Cell(value_725)
                                                        _stmt_stack[-1].append(value_726)
                                                        value_727 = local_t2p_l75_8904cfc5f1_428
                                                        value_728 = _Cell(value_727)
                                                        _stmt_stack[-1].append(value_728)
                                                        value_729 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_728)
                                                        _stmt_stack[-1].append(value_729)
                                                        value_730 = _Cell(value_729)
                                                        _stmt_stack[-1].append(value_730)
                                                        value_731 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_730)
                                                        _stmt_stack[-1].append(value_731)
                                                        value_732 = _Cell(value_731)
                                                        _stmt_stack[-1].append(value_732)
                                                        value_733 = ""
                                                        value_734 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_733,))
                                                        _stmt_stack[-1].append(value_734)
                                                        value_735 = _Cell(value_734)
                                                        _stmt_stack[-1].append(value_735)
                                                        value_736 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_732, value_735)
                                                        _stmt_stack[-1].append(value_736)
                                                        value_737 = _Cell(value_736)
                                                        _stmt_stack[-1].append(value_737)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_738 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_738)
                                                                value_739 = _Cell(value_738)
                                                                _stmt_stack[-1].append(value_739)
                                                                value_740 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_740)
                                                                value_741 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_739, value_740)
                                                                _stmt_stack[-1].append(value_741)
                                                                local_t2p_l90_7eadb0def4_741 = value_741
                                                                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_741)
                                                            with _roots.heap.statement_context:
                                                                value_743 = local_t2p_l90_7eadb0def4_741
                                                                value_744 = _Cell(value_743)
                                                                _stmt_stack[-1].append(value_744)
                                                                value_745 = "toString"
                                                                value_746 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_745,))
                                                                _stmt_stack[-1].append(value_746)
                                                                value_747 = _Cell(value_746)
                                                                _stmt_stack[-1].append(value_747)
                                                                value_748 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_744, value_747)
                                                                _stmt_stack[-1].append(value_748)
                                                                local_t2p_l91_73f9084c56_748 = value_748
                                                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_748)
                                                            with _roots.heap.statement_context:
                                                                value_750 = local_t2p_l90_7eadb0def4_741
                                                                value_751 = _Cell(value_750)
                                                                _stmt_stack[-1].append(value_751)
                                                                value_752 = local_t2p_l91_73f9084c56_748
                                                                value_753 = _Cell(value_752)
                                                                _stmt_stack[-1].append(value_753)
                                                                value_754 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_751, value_753)
                                                                _stmt_stack[-1].append(value_754)
                                                                local_t2p_l92_887e886a3b_754 = value_754
                                                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_754)
                                                            value_756 = local_t2p_l92_887e886a3b_754
                                                            value_757 = _Cell(value_756)
                                                            _stmt_stack[-1].append(value_757)
                                                            value_758 = local_t2p_l90_7eadb0def4_741
                                                            value_759 = _Cell(value_758)
                                                            _stmt_stack[-1].append(value_759)
                                                            value_760 = local_t2p_l91_73f9084c56_748
                                                            value_761 = _Cell(value_760)
                                                            _stmt_stack[-1].append(value_761)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_762 = _Vector([], 0)
                                                                    local_t2p_l93_bae8f70828_762 = _roots.bind(_Cell(value_762))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_764 = _roots.keep(local_t2p_l93_bae8f70828_762)
                                                                value_765 = value_764
                                                            value_766 = _Cell(value_765)
                                                            _stmt_stack[-1].append(value_766)
                                                            value_767 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_757, value_759, value_761, value_766)
                                                            _stmt_stack[-1].append(value_767)
                                                            value_768 = value_767
                                                        value_769 = _Cell(value_768)
                                                        _stmt_stack[-1].append(value_769)
                                                        value_770 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_769)
                                                        _stmt_stack[-1].append(value_770)
                                                        value_771 = _Cell(value_770)
                                                        _stmt_stack[-1].append(value_771)
                                                        value_772 = ""
                                                        value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_772,))
                                                        _stmt_stack[-1].append(value_773)
                                                        value_774 = _Cell(value_773)
                                                        _stmt_stack[-1].append(value_774)
                                                        value_775 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_771, value_774)
                                                        _stmt_stack[-1].append(value_775)
                                                        value_776 = _Cell(value_775)
                                                        _stmt_stack[-1].append(value_776)
                                                        value_777 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_737, value_776)
                                                        _stmt_stack[-1].append(value_777)
                                                        value_778 = _Cell(value_777)
                                                        _stmt_stack[-1].append(value_778)
                                                        value_779 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_726, value_778)
                                                        _stmt_stack[-1].append(value_779)
                                                        raise _Return(value_779)
                                        value_425()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_780 = local_t2p_l53_5fc9cb59f5_12
                                    value_781 = value_780 <= 3
                                    if value_781:
                                        def value_782():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_783 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_783)
                                                        value_784 = _Cell(False)
                                                        _stmt_stack[-1].append(value_784)
                                                        value_785 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_783, value_784)
                                                        _stmt_stack[-1].append(value_785)
                                                        local_t2p_l94_457d2acd90_785 = value_785
                                                        _roots.scopes[-1].append(local_t2p_l94_457d2acd90_785)
                                                    with _roots.heap.statement_context:
                                                        value_787 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_787)
                                                        value_788 = _Cell(False)
                                                        _stmt_stack[-1].append(value_788)
                                                        value_789 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_787, value_788)
                                                        _stmt_stack[-1].append(value_789)
                                                        local_t2p_l95_83189293b8_789 = value_789
                                                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_789)
                                                    with _roots.heap.statement_context:
                                                        value_791 = local_t2p_l94_457d2acd90_785
                                                        value_792 = _Cell(value_791)
                                                        _stmt_stack[-1].append(value_792)
                                                        value_793 = local_t2p_l51_495981ac44_6.get()
                                                        _stmt_stack[-1].append(value_793)
                                                        value_794 = _Cell(value_793)
                                                        _stmt_stack[-1].append(value_794)
                                                        value_795 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_795)
                                                        value_796 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_794, value_795)
                                                        _stmt_stack[-1].append(value_796)
                                                        value_797 = _Cell(value_796)
                                                        _stmt_stack[-1].append(value_797)
                                                        value_798 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_797)
                                                        if value_798:
                                                            value_800 = ">="
                                                            value_801 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_800,))
                                                            _stmt_stack[-1].append(value_801)
                                                            value_799 = value_801
                                                        else:
                                                            value_802 = ">"
                                                            value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_802,))
                                                            _stmt_stack[-1].append(value_803)
                                                            value_799 = value_803
                                                        value_804 = _Cell(value_799)
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_792, value_804)
                                                    with _roots.heap.statement_context:
                                                        value_806 = local_t2p_l95_83189293b8_789
                                                        value_807 = _Cell(value_806)
                                                        _stmt_stack[-1].append(value_807)
                                                        value_808 = local_t2p_l45_43479e4ff3_0.get()
                                                        _stmt_stack[-1].append(value_808)
                                                        value_809 = _Cell(value_808)
                                                        _stmt_stack[-1].append(value_809)
                                                        value_810 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_809)
                                                        _stmt_stack[-1].append(value_810)
                                                        value_811 = _Cell(value_810)
                                                        _stmt_stack[-1].append(value_811)
                                                        value_812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_812)
                                                        value_813 = _Cell(value_812)
                                                        _stmt_stack[-1].append(value_813)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_814 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_814)
                                                                value_815 = _Cell(value_814)
                                                                _stmt_stack[-1].append(value_815)
                                                                value_816 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_816)
                                                                value_817 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_815, value_816)
                                                                _stmt_stack[-1].append(value_817)
                                                                value_818 = _Cell(value_817)
                                                                _stmt_stack[-1].append(value_818)
                                                                value_819 = _roots.keep(_Vector([value_818], 1))
                                                                local_t2p_l96_15cb31a92e_819 = _roots.bind(_Cell(value_819))
                                                            value_821 = _roots.keep(local_t2p_l96_15cb31a92e_819)
                                                            value_822 = value_821
                                                        value_823 = _Cell(value_822)
                                                        _stmt_stack[-1].append(value_823)
                                                        value_824 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_824)
                                                        value_825 = _Cell(True)
                                                        _stmt_stack[-1].append(value_825)
                                                        value_826 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_811, value_813, value_823, value_824, value_825)
                                                        _stmt_stack[-1].append(value_826)
                                                        value_827 = _Cell(value_826)
                                                        _stmt_stack[-1].append(value_827)
                                                        value_828 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_807, value_827)
                                                    with _roots.heap.statement_context:
                                                        value_829 = local_t2p_l95_83189293b8_789
                                                        value_830 = _Cell(value_829)
                                                        _stmt_stack[-1].append(value_830)
                                                        value_831 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_830)
                                                        _stmt_stack[-1].append(value_831)
                                                        value_832 = _Cell(value_831)
                                                        _stmt_stack[-1].append(value_832)
                                                        value_833 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_832)
                                                        if value_833:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_834 = _Cell("minValue")
                                                                    _stmt_stack[-1].append(value_834)
                                                                    value_835 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_835)
                                                                    value_836 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_834, value_835)
                                                                    _stmt_stack[-1].append(value_836)
                                                                    local_t2p_l97_710aa6b62f_836 = value_836
                                                                    _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_836)
                                                                with _roots.heap.statement_context:
                                                                    value_838 = _Cell("unit")
                                                                    _stmt_stack[-1].append(value_838)
                                                                    value_839 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_839)
                                                                    value_840 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_838, value_839)
                                                                    _stmt_stack[-1].append(value_840)
                                                                    local_t2p_l98_fb80d8a83a_840 = value_840
                                                                    _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_840)
                                                                with _roots.heap.statement_context:
                                                                    value_842 = local_t2p_l97_710aa6b62f_836
                                                                    value_843 = _Cell(value_842)
                                                                    _stmt_stack[-1].append(value_843)
                                                                    value_844 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_844)
                                                                    value_845 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_845)
                                                                    value_846 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_844, value_845)
                                                                    _stmt_stack[-1].append(value_846)
                                                                    value_847 = _Cell(value_846)
                                                                    _stmt_stack[-1].append(value_847)
                                                                    value_848 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_848)
                                                                    value_849 = _Cell(value_848)
                                                                    _stmt_stack[-1].append(value_849)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_850 = local_t2p_l51_495981ac44_6.get()
                                                                            _stmt_stack[-1].append(value_850)
                                                                            value_851 = _Cell(value_850)
                                                                            _stmt_stack[-1].append(value_851)
                                                                            value_852 = _Cell("minimum")
                                                                            _stmt_stack[-1].append(value_852)
                                                                            value_853 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_851, value_852)
                                                                            _stmt_stack[-1].append(value_853)
                                                                            value_854 = _Cell(value_853)
                                                                            _stmt_stack[-1].append(value_854)
                                                                            value_855 = _roots.keep(_Vector([value_854], 1))
                                                                            local_t2p_l99_92f082e013_855 = _roots.bind(_Cell(value_855))
                                                                        value_857 = _roots.keep(local_t2p_l99_92f082e013_855)
                                                                        value_858 = value_857
                                                                    value_859 = _Cell(value_858)
                                                                    _stmt_stack[-1].append(value_859)
                                                                    value_860 = _Cell("Number")
                                                                    _stmt_stack[-1].append(value_860)
                                                                    value_861 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_861)
                                                                    value_862 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_847, value_849, value_859, value_860, value_861)
                                                                    _stmt_stack[-1].append(value_862)
                                                                    value_863 = _Cell(value_862)
                                                                    _stmt_stack[-1].append(value_863)
                                                                    value_864 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_843, value_863)
                                                                with _roots.heap.statement_context:
                                                                    value_865 = local_t2p_l98_fb80d8a83a_840
                                                                    value_866 = _Cell(value_865)
                                                                    _stmt_stack[-1].append(value_866)
                                                                    value_867 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:50")
                                                                    _stmt_stack[-1].append(value_867)
                                                                    value_868 = _Cell("getArmenianPlural")
                                                                    _stmt_stack[-1].append(value_868)
                                                                    value_869 = _Cell(3.0)
                                                                    _stmt_stack[-1].append(value_869)
                                                                    value_870 = _Cell("function getArmenianPlural(count, one, many) {\n    return Math.abs(count) === 1 ? one : many;\n}")
                                                                    _stmt_stack[-1].append(value_870)
                                                                    value_871 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_871)
                                                                    value_872 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_872)
                                                                    def value_873():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_873()
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_0c7f4831e3), (state, ))
                                                                    value_874 = _roots.keep(value_873())
                                                                    value_875 = _Cell(value_874)
                                                                    _stmt_stack[-1].append(value_875)
                                                                    value_876 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_867, value_868, value_869, value_870, value_871, value_872, value_875)
                                                                    _stmt_stack[-1].append(value_876)
                                                                    value_877 = _Cell(value_876)
                                                                    _stmt_stack[-1].append(value_877)
                                                                    value_878 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_878)
                                                                    value_879 = _Cell(value_878)
                                                                    _stmt_stack[-1].append(value_879)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_880 = local_t2p_l97_710aa6b62f_836
                                                                            value_881 = _Cell(value_880)
                                                                            _stmt_stack[-1].append(value_881)
                                                                            value_882 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_881)
                                                                            _stmt_stack[-1].append(value_882)
                                                                            value_883 = _Cell(value_882)
                                                                            _stmt_stack[-1].append(value_883)
                                                                            value_884 = local_t2p_l95_83189293b8_789
                                                                            value_885 = _Cell(value_884)
                                                                            _stmt_stack[-1].append(value_885)
                                                                            value_886 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_885)
                                                                            _stmt_stack[-1].append(value_886)
                                                                            value_887 = _Cell(value_886)
                                                                            _stmt_stack[-1].append(value_887)
                                                                            value_888 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_888)
                                                                            value_889 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_887, value_888)
                                                                            _stmt_stack[-1].append(value_889)
                                                                            value_890 = _Cell(value_889)
                                                                            _stmt_stack[-1].append(value_890)
                                                                            value_891 = _Cell("one")
                                                                            _stmt_stack[-1].append(value_891)
                                                                            value_892 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_890, value_891)
                                                                            _stmt_stack[-1].append(value_892)
                                                                            value_893 = _Cell(value_892)
                                                                            _stmt_stack[-1].append(value_893)
                                                                            value_894 = local_t2p_l95_83189293b8_789
                                                                            value_895 = _Cell(value_894)
                                                                            _stmt_stack[-1].append(value_895)
                                                                            value_896 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_895)
                                                                            _stmt_stack[-1].append(value_896)
                                                                            value_897 = _Cell(value_896)
                                                                            _stmt_stack[-1].append(value_897)
                                                                            value_898 = _Cell("unit")
                                                                            _stmt_stack[-1].append(value_898)
                                                                            value_899 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_897, value_898)
                                                                            _stmt_stack[-1].append(value_899)
                                                                            value_900 = _Cell(value_899)
                                                                            _stmt_stack[-1].append(value_900)
                                                                            value_901 = _Cell("many")
                                                                            _stmt_stack[-1].append(value_901)
                                                                            value_902 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_900, value_901)
                                                                            _stmt_stack[-1].append(value_902)
                                                                            value_903 = _Cell(value_902)
                                                                            _stmt_stack[-1].append(value_903)
                                                                            value_904 = _roots.keep(_Vector([value_883, value_893, value_903], 3))
                                                                            local_t2p_l100_b145b592de_904 = _roots.bind(_Cell(value_904))
                                                                        value_906 = _roots.keep(local_t2p_l100_b145b592de_904)
                                                                        value_907 = value_906
                                                                    value_908 = _Cell(value_907)
                                                                    _stmt_stack[-1].append(value_908)
                                                                    value_909 = _Cell("getArmenianPlural")
                                                                    _stmt_stack[-1].append(value_909)
                                                                    value_910 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_910)
                                                                    value_911 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_877, value_879, value_908, value_909, value_910)
                                                                    _stmt_stack[-1].append(value_911)
                                                                    value_912 = _Cell(value_911)
                                                                    _stmt_stack[-1].append(value_912)
                                                                    value_913 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_866, value_912)
                                                                with _roots.heap.statement_context:
                                                                    value_914 = "Չափազանց փոքր արժեք․ սպասվում է, որ "
                                                                    value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_914,))
                                                                    _stmt_stack[-1].append(value_915)
                                                                    value_916 = _Cell(value_915)
                                                                    _stmt_stack[-1].append(value_916)
                                                                    value_917 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:146")
                                                                    _stmt_stack[-1].append(value_917)
                                                                    value_918 = _Cell("withDefiniteArticle")
                                                                    _stmt_stack[-1].append(value_918)
                                                                    value_919 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_919)
                                                                    value_920 = _Cell("function withDefiniteArticle(word) {\n    if (!word)\n        return \"\";\n    const vowels = [\"ա\", \"ե\", \"ը\", \"ի\", \"ո\", \"ու\", \"օ\"];\n    const lastChar = word[word.length - 1];\n    return word + (vowels.includes(lastChar) ? \"ն\" : \"ը\");\n}")
                                                                    _stmt_stack[-1].append(value_920)
                                                                    value_921 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_921)
                                                                    value_922 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_922)
                                                                    def value_923():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_923()
                                                                        return _Function(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8), (state, ))
                                                                    value_924 = _roots.keep(value_923())
                                                                    value_925 = _Cell(value_924)
                                                                    _stmt_stack[-1].append(value_925)
                                                                    value_926 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_917, value_918, value_919, value_920, value_921, value_922, value_925)
                                                                    _stmt_stack[-1].append(value_926)
                                                                    value_927 = _Cell(value_926)
                                                                    _stmt_stack[-1].append(value_927)
                                                                    value_928 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_928)
                                                                    value_929 = _Cell(value_928)
                                                                    _stmt_stack[-1].append(value_929)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_930 = local_t2p_l51_495981ac44_6.get()
                                                                            _stmt_stack[-1].append(value_930)
                                                                            value_931 = _Cell(value_930)
                                                                            _stmt_stack[-1].append(value_931)
                                                                            value_932 = _Cell("origin")
                                                                            _stmt_stack[-1].append(value_932)
                                                                            value_933 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_931, value_932)
                                                                            _stmt_stack[-1].append(value_933)
                                                                            value_934 = _Cell(value_933)
                                                                            _stmt_stack[-1].append(value_934)
                                                                            value_935 = _roots.keep(_Vector([value_934], 1))
                                                                            local_t2p_l101_11840e347f_935 = _roots.bind(_Cell(value_935))
                                                                        value_937 = _roots.keep(local_t2p_l101_11840e347f_935)
                                                                        value_938 = value_937
                                                                    value_939 = _Cell(value_938)
                                                                    _stmt_stack[-1].append(value_939)
                                                                    value_940 = _Cell("withDefiniteArticle")
                                                                    _stmt_stack[-1].append(value_940)
                                                                    value_941 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_941)
                                                                    value_942 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_927, value_929, value_939, value_940, value_941)
                                                                    _stmt_stack[-1].append(value_942)
                                                                    value_943 = _Cell(value_942)
                                                                    _stmt_stack[-1].append(value_943)
                                                                    value_944 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_943)
                                                                    _stmt_stack[-1].append(value_944)
                                                                    value_945 = _Cell(value_944)
                                                                    _stmt_stack[-1].append(value_945)
                                                                    value_946 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_916, value_945)
                                                                    _stmt_stack[-1].append(value_946)
                                                                    value_947 = _Cell(value_946)
                                                                    _stmt_stack[-1].append(value_947)
                                                                    value_948 = " կունենա "
                                                                    value_949 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_948,))
                                                                    _stmt_stack[-1].append(value_949)
                                                                    value_950 = _Cell(value_949)
                                                                    _stmt_stack[-1].append(value_950)
                                                                    value_951 = local_t2p_l94_457d2acd90_785
                                                                    value_952 = _Cell(value_951)
                                                                    _stmt_stack[-1].append(value_952)
                                                                    value_953 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_952)
                                                                    _stmt_stack[-1].append(value_953)
                                                                    value_954 = _Cell(value_953)
                                                                    _stmt_stack[-1].append(value_954)
                                                                    value_955 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_954)
                                                                    _stmt_stack[-1].append(value_955)
                                                                    value_956 = _Cell(value_955)
                                                                    _stmt_stack[-1].append(value_956)
                                                                    value_957 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_950, value_956)
                                                                    _stmt_stack[-1].append(value_957)
                                                                    value_958 = _Cell(value_957)
                                                                    _stmt_stack[-1].append(value_958)
                                                                    value_959 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_947, value_958)
                                                                    _stmt_stack[-1].append(value_959)
                                                                    value_960 = _Cell(value_959)
                                                                    _stmt_stack[-1].append(value_960)
                                                                    value_961 = ""
                                                                    value_962 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_961,))
                                                                    _stmt_stack[-1].append(value_962)
                                                                    value_963 = _Cell(value_962)
                                                                    _stmt_stack[-1].append(value_963)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_964 = local_t2p_l51_495981ac44_6.get()
                                                                            _stmt_stack[-1].append(value_964)
                                                                            value_965 = _Cell(value_964)
                                                                            _stmt_stack[-1].append(value_965)
                                                                            value_966 = _Cell("minimum")
                                                                            _stmt_stack[-1].append(value_966)
                                                                            value_967 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_965, value_966)
                                                                            _stmt_stack[-1].append(value_967)
                                                                            local_t2p_l102_cfdbf1cea5_967 = value_967
                                                                            _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_967)
                                                                        with _roots.heap.statement_context:
                                                                            value_969 = local_t2p_l102_cfdbf1cea5_967
                                                                            value_970 = _Cell(value_969)
                                                                            _stmt_stack[-1].append(value_970)
                                                                            value_971 = "toString"
                                                                            value_972 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_971,))
                                                                            _stmt_stack[-1].append(value_972)
                                                                            value_973 = _Cell(value_972)
                                                                            _stmt_stack[-1].append(value_973)
                                                                            value_974 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_970, value_973)
                                                                            _stmt_stack[-1].append(value_974)
                                                                            local_t2p_l103_c6600a5705_974 = value_974
                                                                            _roots.scopes[-1].append(local_t2p_l103_c6600a5705_974)
                                                                        with _roots.heap.statement_context:
                                                                            value_976 = local_t2p_l102_cfdbf1cea5_967
                                                                            value_977 = _Cell(value_976)
                                                                            _stmt_stack[-1].append(value_977)
                                                                            value_978 = local_t2p_l103_c6600a5705_974
                                                                            value_979 = _Cell(value_978)
                                                                            _stmt_stack[-1].append(value_979)
                                                                            value_980 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_977, value_979)
                                                                            _stmt_stack[-1].append(value_980)
                                                                            local_t2p_l104_7e36effbcb_980 = value_980
                                                                            _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_980)
                                                                        value_982 = local_t2p_l104_7e36effbcb_980
                                                                        value_983 = _Cell(value_982)
                                                                        _stmt_stack[-1].append(value_983)
                                                                        value_984 = local_t2p_l102_cfdbf1cea5_967
                                                                        value_985 = _Cell(value_984)
                                                                        _stmt_stack[-1].append(value_985)
                                                                        value_986 = local_t2p_l103_c6600a5705_974
                                                                        value_987 = _Cell(value_986)
                                                                        _stmt_stack[-1].append(value_987)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_988 = _Vector([], 0)
                                                                                local_t2p_l105_94afa48e74_988 = _roots.bind(_Cell(value_988))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            value_990 = _roots.keep(local_t2p_l105_94afa48e74_988)
                                                                            value_991 = value_990
                                                                        value_992 = _Cell(value_991)
                                                                        _stmt_stack[-1].append(value_992)
                                                                        value_993 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_983, value_985, value_987, value_992)
                                                                        _stmt_stack[-1].append(value_993)
                                                                        value_994 = value_993
                                                                    value_995 = _Cell(value_994)
                                                                    _stmt_stack[-1].append(value_995)
                                                                    value_996 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_995)
                                                                    _stmt_stack[-1].append(value_996)
                                                                    value_997 = _Cell(value_996)
                                                                    _stmt_stack[-1].append(value_997)
                                                                    value_998 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_963, value_997)
                                                                    _stmt_stack[-1].append(value_998)
                                                                    value_999 = _Cell(value_998)
                                                                    _stmt_stack[-1].append(value_999)
                                                                    value_1000 = " "
                                                                    value_1001 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1000,))
                                                                    _stmt_stack[-1].append(value_1001)
                                                                    value_1002 = _Cell(value_1001)
                                                                    _stmt_stack[-1].append(value_1002)
                                                                    value_1003 = local_t2p_l98_fb80d8a83a_840
                                                                    value_1004 = _Cell(value_1003)
                                                                    _stmt_stack[-1].append(value_1004)
                                                                    value_1005 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1004)
                                                                    _stmt_stack[-1].append(value_1005)
                                                                    value_1006 = _Cell(value_1005)
                                                                    _stmt_stack[-1].append(value_1006)
                                                                    value_1007 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1006)
                                                                    _stmt_stack[-1].append(value_1007)
                                                                    value_1008 = _Cell(value_1007)
                                                                    _stmt_stack[-1].append(value_1008)
                                                                    value_1009 = ""
                                                                    value_1010 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1009,))
                                                                    _stmt_stack[-1].append(value_1010)
                                                                    value_1011 = _Cell(value_1010)
                                                                    _stmt_stack[-1].append(value_1011)
                                                                    value_1012 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1008, value_1011)
                                                                    _stmt_stack[-1].append(value_1012)
                                                                    value_1013 = _Cell(value_1012)
                                                                    _stmt_stack[-1].append(value_1013)
                                                                    value_1014 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1002, value_1013)
                                                                    _stmt_stack[-1].append(value_1014)
                                                                    value_1015 = _Cell(value_1014)
                                                                    _stmt_stack[-1].append(value_1015)
                                                                    value_1016 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_999, value_1015)
                                                                    _stmt_stack[-1].append(value_1016)
                                                                    value_1017 = _Cell(value_1016)
                                                                    _stmt_stack[-1].append(value_1017)
                                                                    value_1018 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_960, value_1017)
                                                                    _stmt_stack[-1].append(value_1018)
                                                                    raise _Return(value_1018)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1019 = "Չափազանց փոքր արժեք․ սպասվում է, որ "
                                                        value_1020 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1019,))
                                                        _stmt_stack[-1].append(value_1020)
                                                        value_1021 = _Cell(value_1020)
                                                        _stmt_stack[-1].append(value_1021)
                                                        value_1022 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:146")
                                                        _stmt_stack[-1].append(value_1022)
                                                        value_1023 = _Cell("withDefiniteArticle")
                                                        _stmt_stack[-1].append(value_1023)
                                                        value_1024 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_1024)
                                                        value_1025 = _Cell("function withDefiniteArticle(word) {\n    if (!word)\n        return \"\";\n    const vowels = [\"ա\", \"ե\", \"ը\", \"ի\", \"ո\", \"ու\", \"օ\"];\n    const lastChar = word[word.length - 1];\n    return word + (vowels.includes(lastChar) ? \"ն\" : \"ը\");\n}")
                                                        _stmt_stack[-1].append(value_1025)
                                                        value_1026 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1026)
                                                        value_1027 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1027)
                                                        def value_1028():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_1028()
                                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8), (state, ))
                                                        value_1029 = _roots.keep(value_1028())
                                                        value_1030 = _Cell(value_1029)
                                                        _stmt_stack[-1].append(value_1030)
                                                        value_1031 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1022, value_1023, value_1024, value_1025, value_1026, value_1027, value_1030)
                                                        _stmt_stack[-1].append(value_1031)
                                                        value_1032 = _Cell(value_1031)
                                                        _stmt_stack[-1].append(value_1032)
                                                        value_1033 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1033)
                                                        value_1034 = _Cell(value_1033)
                                                        _stmt_stack[-1].append(value_1034)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1035 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_1035)
                                                                value_1036 = _Cell(value_1035)
                                                                _stmt_stack[-1].append(value_1036)
                                                                value_1037 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_1037)
                                                                value_1038 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1036, value_1037)
                                                                _stmt_stack[-1].append(value_1038)
                                                                value_1039 = _Cell(value_1038)
                                                                _stmt_stack[-1].append(value_1039)
                                                                value_1040 = _roots.keep(_Vector([value_1039], 1))
                                                                local_t2p_l106_ce297db04e_1040 = _roots.bind(_Cell(value_1040))
                                                            value_1042 = _roots.keep(local_t2p_l106_ce297db04e_1040)
                                                            value_1043 = value_1042
                                                        value_1044 = _Cell(value_1043)
                                                        _stmt_stack[-1].append(value_1044)
                                                        value_1045 = _Cell("withDefiniteArticle")
                                                        _stmt_stack[-1].append(value_1045)
                                                        value_1046 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1046)
                                                        value_1047 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1032, value_1034, value_1044, value_1045, value_1046)
                                                        _stmt_stack[-1].append(value_1047)
                                                        value_1048 = _Cell(value_1047)
                                                        _stmt_stack[-1].append(value_1048)
                                                        value_1049 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1048)
                                                        _stmt_stack[-1].append(value_1049)
                                                        value_1050 = _Cell(value_1049)
                                                        _stmt_stack[-1].append(value_1050)
                                                        value_1051 = " լինի "
                                                        value_1052 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1051,))
                                                        _stmt_stack[-1].append(value_1052)
                                                        value_1053 = _Cell(value_1052)
                                                        _stmt_stack[-1].append(value_1053)
                                                        value_1054 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1050, value_1053)
                                                        _stmt_stack[-1].append(value_1054)
                                                        value_1055 = _Cell(value_1054)
                                                        _stmt_stack[-1].append(value_1055)
                                                        value_1056 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1021, value_1055)
                                                        _stmt_stack[-1].append(value_1056)
                                                        value_1057 = _Cell(value_1056)
                                                        _stmt_stack[-1].append(value_1057)
                                                        value_1058 = local_t2p_l94_457d2acd90_785
                                                        value_1059 = _Cell(value_1058)
                                                        _stmt_stack[-1].append(value_1059)
                                                        value_1060 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1059)
                                                        _stmt_stack[-1].append(value_1060)
                                                        value_1061 = _Cell(value_1060)
                                                        _stmt_stack[-1].append(value_1061)
                                                        value_1062 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1061)
                                                        _stmt_stack[-1].append(value_1062)
                                                        value_1063 = _Cell(value_1062)
                                                        _stmt_stack[-1].append(value_1063)
                                                        value_1064 = ""
                                                        value_1065 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1064,))
                                                        _stmt_stack[-1].append(value_1065)
                                                        value_1066 = _Cell(value_1065)
                                                        _stmt_stack[-1].append(value_1066)
                                                        value_1067 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1063, value_1066)
                                                        _stmt_stack[-1].append(value_1067)
                                                        value_1068 = _Cell(value_1067)
                                                        _stmt_stack[-1].append(value_1068)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1069 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_1069)
                                                                value_1070 = _Cell(value_1069)
                                                                _stmt_stack[-1].append(value_1070)
                                                                value_1071 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_1071)
                                                                value_1072 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1070, value_1071)
                                                                _stmt_stack[-1].append(value_1072)
                                                                local_t2p_l107_4e12ac27c8_1072 = value_1072
                                                                _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_1072)
                                                            with _roots.heap.statement_context:
                                                                value_1074 = local_t2p_l107_4e12ac27c8_1072
                                                                value_1075 = _Cell(value_1074)
                                                                _stmt_stack[-1].append(value_1075)
                                                                value_1076 = "toString"
                                                                value_1077 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1076,))
                                                                _stmt_stack[-1].append(value_1077)
                                                                value_1078 = _Cell(value_1077)
                                                                _stmt_stack[-1].append(value_1078)
                                                                value_1079 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1075, value_1078)
                                                                _stmt_stack[-1].append(value_1079)
                                                                local_t2p_l108_d9cd7b3475_1079 = value_1079
                                                                _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_1079)
                                                            with _roots.heap.statement_context:
                                                                value_1081 = local_t2p_l107_4e12ac27c8_1072
                                                                value_1082 = _Cell(value_1081)
                                                                _stmt_stack[-1].append(value_1082)
                                                                value_1083 = local_t2p_l108_d9cd7b3475_1079
                                                                value_1084 = _Cell(value_1083)
                                                                _stmt_stack[-1].append(value_1084)
                                                                value_1085 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1082, value_1084)
                                                                _stmt_stack[-1].append(value_1085)
                                                                local_t2p_l109_9cb708f1bd_1085 = value_1085
                                                                _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_1085)
                                                            value_1087 = local_t2p_l109_9cb708f1bd_1085
                                                            value_1088 = _Cell(value_1087)
                                                            _stmt_stack[-1].append(value_1088)
                                                            value_1089 = local_t2p_l107_4e12ac27c8_1072
                                                            value_1090 = _Cell(value_1089)
                                                            _stmt_stack[-1].append(value_1090)
                                                            value_1091 = local_t2p_l108_d9cd7b3475_1079
                                                            value_1092 = _Cell(value_1091)
                                                            _stmt_stack[-1].append(value_1092)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1093 = _Vector([], 0)
                                                                    local_t2p_l110_ea352cdc7a_1093 = _roots.bind(_Cell(value_1093))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1095 = _roots.keep(local_t2p_l110_ea352cdc7a_1093)
                                                                value_1096 = value_1095
                                                            value_1097 = _Cell(value_1096)
                                                            _stmt_stack[-1].append(value_1097)
                                                            value_1098 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1088, value_1090, value_1092, value_1097)
                                                            _stmt_stack[-1].append(value_1098)
                                                            value_1099 = value_1098
                                                        value_1100 = _Cell(value_1099)
                                                        _stmt_stack[-1].append(value_1100)
                                                        value_1101 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1100)
                                                        _stmt_stack[-1].append(value_1101)
                                                        value_1102 = _Cell(value_1101)
                                                        _stmt_stack[-1].append(value_1102)
                                                        value_1103 = ""
                                                        value_1104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1103,))
                                                        _stmt_stack[-1].append(value_1104)
                                                        value_1105 = _Cell(value_1104)
                                                        _stmt_stack[-1].append(value_1105)
                                                        value_1106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1102, value_1105)
                                                        _stmt_stack[-1].append(value_1106)
                                                        value_1107 = _Cell(value_1106)
                                                        _stmt_stack[-1].append(value_1107)
                                                        value_1108 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1068, value_1107)
                                                        _stmt_stack[-1].append(value_1108)
                                                        value_1109 = _Cell(value_1108)
                                                        _stmt_stack[-1].append(value_1109)
                                                        value_1110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1057, value_1109)
                                                        _stmt_stack[-1].append(value_1110)
                                                        raise _Return(value_1110)
                                        value_782()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1111 = local_t2p_l53_5fc9cb59f5_12
                                    value_1112 = value_1111 <= 4
                                    if value_1112:
                                        def value_1113():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1114 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_1114)
                                                        value_1115 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1115)
                                                        value_1116 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1114, value_1115)
                                                        _stmt_stack[-1].append(value_1116)
                                                        local_t2p_l111_90fcc95819_1116 = value_1116
                                                        _roots.scopes[-1].append(local_t2p_l111_90fcc95819_1116)
                                                    with _roots.heap.statement_context:
                                                        value_1118 = local_t2p_l111_90fcc95819_1116
                                                        value_1119 = _Cell(value_1118)
                                                        _stmt_stack[-1].append(value_1119)
                                                        value_1120 = local_t2p_l51_495981ac44_6.get()
                                                        _stmt_stack[-1].append(value_1120)
                                                        value_1121 = _Cell(value_1120)
                                                        _stmt_stack[-1].append(value_1121)
                                                        value_1122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1119, value_1121)
                                                    with _roots.heap.statement_context:
                                                        value_1123 = local_t2p_l111_90fcc95819_1116
                                                        value_1124 = _Cell(value_1123)
                                                        _stmt_stack[-1].append(value_1124)
                                                        value_1125 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1124)
                                                        _stmt_stack[-1].append(value_1125)
                                                        value_1126 = _Cell(value_1125)
                                                        _stmt_stack[-1].append(value_1126)
                                                        value_1127 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1127)
                                                        value_1128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1126, value_1127)
                                                        _stmt_stack[-1].append(value_1128)
                                                        value_1129 = _Cell(value_1128)
                                                        _stmt_stack[-1].append(value_1129)
                                                        value_1130 = "starts_with"
                                                        value_1131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1130,))
                                                        _stmt_stack[-1].append(value_1131)
                                                        value_1132 = _Cell(value_1131)
                                                        _stmt_stack[-1].append(value_1132)
                                                        value_1133 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1129, value_1132)
                                                        value_1134 = value_1133
                                                        value_1135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1134,))
                                                        _stmt_stack[-1].append(value_1135)
                                                        value_1136 = _Cell(value_1135)
                                                        _stmt_stack[-1].append(value_1136)
                                                        value_1137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1136)
                                                        if value_1137:
                                                            with _roots.heap.statement_context:
                                                                value_1138 = "Սխալ տող․ պետք է սկսվի \""
                                                                value_1139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1138,))
                                                                _stmt_stack[-1].append(value_1139)
                                                                value_1140 = _Cell(value_1139)
                                                                _stmt_stack[-1].append(value_1140)
                                                                value_1141 = local_t2p_l111_90fcc95819_1116
                                                                value_1142 = _Cell(value_1141)
                                                                _stmt_stack[-1].append(value_1142)
                                                                value_1143 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1142)
                                                                _stmt_stack[-1].append(value_1143)
                                                                value_1144 = _Cell(value_1143)
                                                                _stmt_stack[-1].append(value_1144)
                                                                value_1145 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1144, value_1145)
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = _Cell(value_1146)
                                                                _stmt_stack[-1].append(value_1147)
                                                                value_1148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1147)
                                                                _stmt_stack[-1].append(value_1148)
                                                                value_1149 = _Cell(value_1148)
                                                                _stmt_stack[-1].append(value_1149)
                                                                value_1150 = "\"-ով"
                                                                value_1151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1150,))
                                                                _stmt_stack[-1].append(value_1151)
                                                                value_1152 = _Cell(value_1151)
                                                                _stmt_stack[-1].append(value_1152)
                                                                value_1153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1149, value_1152)
                                                                _stmt_stack[-1].append(value_1153)
                                                                value_1154 = _Cell(value_1153)
                                                                _stmt_stack[-1].append(value_1154)
                                                                value_1155 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1140, value_1154)
                                                                _stmt_stack[-1].append(value_1155)
                                                                raise _Return(value_1155)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1156 = local_t2p_l111_90fcc95819_1116
                                                        value_1157 = _Cell(value_1156)
                                                        _stmt_stack[-1].append(value_1157)
                                                        value_1158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1157)
                                                        _stmt_stack[-1].append(value_1158)
                                                        value_1159 = _Cell(value_1158)
                                                        _stmt_stack[-1].append(value_1159)
                                                        value_1160 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1160)
                                                        value_1161 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1159, value_1160)
                                                        _stmt_stack[-1].append(value_1161)
                                                        value_1162 = _Cell(value_1161)
                                                        _stmt_stack[-1].append(value_1162)
                                                        value_1163 = "ends_with"
                                                        value_1164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1163,))
                                                        _stmt_stack[-1].append(value_1164)
                                                        value_1165 = _Cell(value_1164)
                                                        _stmt_stack[-1].append(value_1165)
                                                        value_1166 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1162, value_1165)
                                                        value_1167 = value_1166
                                                        value_1168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1167,))
                                                        _stmt_stack[-1].append(value_1168)
                                                        value_1169 = _Cell(value_1168)
                                                        _stmt_stack[-1].append(value_1169)
                                                        value_1170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1169)
                                                        if value_1170:
                                                            with _roots.heap.statement_context:
                                                                value_1171 = "Սխալ տող․ պետք է ավարտվի \""
                                                                value_1172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1171,))
                                                                _stmt_stack[-1].append(value_1172)
                                                                value_1173 = _Cell(value_1172)
                                                                _stmt_stack[-1].append(value_1173)
                                                                value_1174 = local_t2p_l111_90fcc95819_1116
                                                                value_1175 = _Cell(value_1174)
                                                                _stmt_stack[-1].append(value_1175)
                                                                value_1176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1175)
                                                                _stmt_stack[-1].append(value_1176)
                                                                value_1177 = _Cell(value_1176)
                                                                _stmt_stack[-1].append(value_1177)
                                                                value_1178 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_1178)
                                                                value_1179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1177, value_1178)
                                                                _stmt_stack[-1].append(value_1179)
                                                                value_1180 = _Cell(value_1179)
                                                                _stmt_stack[-1].append(value_1180)
                                                                value_1181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1180)
                                                                _stmt_stack[-1].append(value_1181)
                                                                value_1182 = _Cell(value_1181)
                                                                _stmt_stack[-1].append(value_1182)
                                                                value_1183 = "\"-ով"
                                                                value_1184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1183,))
                                                                _stmt_stack[-1].append(value_1184)
                                                                value_1185 = _Cell(value_1184)
                                                                _stmt_stack[-1].append(value_1185)
                                                                value_1186 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1182, value_1185)
                                                                _stmt_stack[-1].append(value_1186)
                                                                value_1187 = _Cell(value_1186)
                                                                _stmt_stack[-1].append(value_1187)
                                                                value_1188 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1173, value_1187)
                                                                _stmt_stack[-1].append(value_1188)
                                                                raise _Return(value_1188)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1189 = local_t2p_l111_90fcc95819_1116
                                                        value_1190 = _Cell(value_1189)
                                                        _stmt_stack[-1].append(value_1190)
                                                        value_1191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1190)
                                                        _stmt_stack[-1].append(value_1191)
                                                        value_1192 = _Cell(value_1191)
                                                        _stmt_stack[-1].append(value_1192)
                                                        value_1193 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1193)
                                                        value_1194 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1192, value_1193)
                                                        _stmt_stack[-1].append(value_1194)
                                                        value_1195 = _Cell(value_1194)
                                                        _stmt_stack[-1].append(value_1195)
                                                        value_1196 = "includes"
                                                        value_1197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1196,))
                                                        _stmt_stack[-1].append(value_1197)
                                                        value_1198 = _Cell(value_1197)
                                                        _stmt_stack[-1].append(value_1198)
                                                        value_1199 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1195, value_1198)
                                                        value_1200 = value_1199
                                                        value_1201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1200,))
                                                        _stmt_stack[-1].append(value_1201)
                                                        value_1202 = _Cell(value_1201)
                                                        _stmt_stack[-1].append(value_1202)
                                                        value_1203 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1202)
                                                        if value_1203:
                                                            with _roots.heap.statement_context:
                                                                value_1204 = "Սխալ տող․ պետք է պարունակի \""
                                                                value_1205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1204,))
                                                                _stmt_stack[-1].append(value_1205)
                                                                value_1206 = _Cell(value_1205)
                                                                _stmt_stack[-1].append(value_1206)
                                                                value_1207 = local_t2p_l111_90fcc95819_1116
                                                                value_1208 = _Cell(value_1207)
                                                                _stmt_stack[-1].append(value_1208)
                                                                value_1209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1208)
                                                                _stmt_stack[-1].append(value_1209)
                                                                value_1210 = _Cell(value_1209)
                                                                _stmt_stack[-1].append(value_1210)
                                                                value_1211 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_1211)
                                                                value_1212 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1210, value_1211)
                                                                _stmt_stack[-1].append(value_1212)
                                                                value_1213 = _Cell(value_1212)
                                                                _stmt_stack[-1].append(value_1213)
                                                                value_1214 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1213)
                                                                _stmt_stack[-1].append(value_1214)
                                                                value_1215 = _Cell(value_1214)
                                                                _stmt_stack[-1].append(value_1215)
                                                                value_1216 = "\""
                                                                value_1217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1216,))
                                                                _stmt_stack[-1].append(value_1217)
                                                                value_1218 = _Cell(value_1217)
                                                                _stmt_stack[-1].append(value_1218)
                                                                value_1219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1215, value_1218)
                                                                _stmt_stack[-1].append(value_1219)
                                                                value_1220 = _Cell(value_1219)
                                                                _stmt_stack[-1].append(value_1220)
                                                                value_1221 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1206, value_1220)
                                                                _stmt_stack[-1].append(value_1221)
                                                                raise _Return(value_1221)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1222 = local_t2p_l111_90fcc95819_1116
                                                        value_1223 = _Cell(value_1222)
                                                        _stmt_stack[-1].append(value_1223)
                                                        value_1224 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1223)
                                                        _stmt_stack[-1].append(value_1224)
                                                        value_1225 = _Cell(value_1224)
                                                        _stmt_stack[-1].append(value_1225)
                                                        value_1226 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1226)
                                                        value_1227 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1225, value_1226)
                                                        _stmt_stack[-1].append(value_1227)
                                                        value_1228 = _Cell(value_1227)
                                                        _stmt_stack[-1].append(value_1228)
                                                        value_1229 = "regex"
                                                        value_1230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1229,))
                                                        _stmt_stack[-1].append(value_1230)
                                                        value_1231 = _Cell(value_1230)
                                                        _stmt_stack[-1].append(value_1231)
                                                        value_1232 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1228, value_1231)
                                                        value_1233 = value_1232
                                                        value_1234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1233,))
                                                        _stmt_stack[-1].append(value_1234)
                                                        value_1235 = _Cell(value_1234)
                                                        _stmt_stack[-1].append(value_1235)
                                                        value_1236 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1235)
                                                        if value_1236:
                                                            with _roots.heap.statement_context:
                                                                value_1237 = "Սխալ տող․ պետք է համապատասխանի "
                                                                value_1238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1237,))
                                                                _stmt_stack[-1].append(value_1238)
                                                                value_1239 = _Cell(value_1238)
                                                                _stmt_stack[-1].append(value_1239)
                                                                value_1240 = local_t2p_l111_90fcc95819_1116
                                                                value_1241 = _Cell(value_1240)
                                                                _stmt_stack[-1].append(value_1241)
                                                                value_1242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1241)
                                                                _stmt_stack[-1].append(value_1242)
                                                                value_1243 = _Cell(value_1242)
                                                                _stmt_stack[-1].append(value_1243)
                                                                value_1244 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_1244)
                                                                value_1245 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1243, value_1244)
                                                                _stmt_stack[-1].append(value_1245)
                                                                value_1246 = _Cell(value_1245)
                                                                _stmt_stack[-1].append(value_1246)
                                                                value_1247 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1246)
                                                                _stmt_stack[-1].append(value_1247)
                                                                value_1248 = _Cell(value_1247)
                                                                _stmt_stack[-1].append(value_1248)
                                                                value_1249 = " ձևաչափին"
                                                                value_1250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1249,))
                                                                _stmt_stack[-1].append(value_1250)
                                                                value_1251 = _Cell(value_1250)
                                                                _stmt_stack[-1].append(value_1251)
                                                                value_1252 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1248, value_1251)
                                                                _stmt_stack[-1].append(value_1252)
                                                                value_1253 = _Cell(value_1252)
                                                                _stmt_stack[-1].append(value_1253)
                                                                value_1254 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1239, value_1253)
                                                                _stmt_stack[-1].append(value_1254)
                                                                raise _Return(value_1254)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1255 = "Սխալ "
                                                        value_1256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1255,))
                                                        _stmt_stack[-1].append(value_1256)
                                                        value_1257 = _Cell(value_1256)
                                                        _stmt_stack[-1].append(value_1257)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1258 = local_t2p_l46_1d7e83e9bb_1.get()
                                                                _stmt_stack[-1].append(value_1258)
                                                                value_1259 = _Cell(value_1258)
                                                                _stmt_stack[-1].append(value_1259)
                                                                value_1260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1259)
                                                                _stmt_stack[-1].append(value_1260)
                                                                value_1261 = _Cell(value_1260)
                                                                _stmt_stack[-1].append(value_1261)
                                                                value_1262 = local_t2p_l111_90fcc95819_1116
                                                                value_1263 = _Cell(value_1262)
                                                                _stmt_stack[-1].append(value_1263)
                                                                value_1264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1263)
                                                                _stmt_stack[-1].append(value_1264)
                                                                value_1265 = _Cell(value_1264)
                                                                _stmt_stack[-1].append(value_1265)
                                                                value_1266 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1266)
                                                                value_1267 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1265, value_1266)
                                                                _stmt_stack[-1].append(value_1267)
                                                                value_1268 = _Cell(value_1267)
                                                                _stmt_stack[-1].append(value_1268)
                                                                value_1269 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1261, value_1268)
                                                                _stmt_stack[-1].append(value_1269)
                                                                local_t2p_l112_d2555c70f0_1269 = value_1269
                                                                _roots.scopes[-1].append(local_t2p_l112_d2555c70f0_1269)
                                                            value_1271 = local_t2p_l112_d2555c70f0_1269
                                                            value_1272 = value_1271.tag
                                                            value_1273 = value_1272 == 0
                                                            value_1274 = value_1273
                                                            if not value_1273:
                                                                value_1275 = local_t2p_l112_d2555c70f0_1269
                                                                value_1276 = value_1275.tag
                                                                value_1277 = value_1276 == 1
                                                                value_1274 = value_1277
                                                            if value_1274:
                                                                value_1279 = local_t2p_l51_495981ac44_6.get()
                                                                _stmt_stack[-1].append(value_1279)
                                                                value_1280 = _Cell(value_1279)
                                                                _stmt_stack[-1].append(value_1280)
                                                                value_1281 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1281)
                                                                value_1282 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1280, value_1281)
                                                                _stmt_stack[-1].append(value_1282)
                                                                value_1278 = value_1282
                                                            else:
                                                                value_1283 = local_t2p_l112_d2555c70f0_1269
                                                                value_1278 = value_1283
                                                            value_1284 = _roots.keep(value_1278)
                                                        value_1285 = _Cell(value_1284)
                                                        _stmt_stack[-1].append(value_1285)
                                                        value_1286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1285)
                                                        _stmt_stack[-1].append(value_1286)
                                                        value_1287 = _Cell(value_1286)
                                                        _stmt_stack[-1].append(value_1287)
                                                        value_1288 = ""
                                                        value_1289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1288,))
                                                        _stmt_stack[-1].append(value_1289)
                                                        value_1290 = _Cell(value_1289)
                                                        _stmt_stack[-1].append(value_1290)
                                                        value_1291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1287, value_1290)
                                                        _stmt_stack[-1].append(value_1291)
                                                        value_1292 = _Cell(value_1291)
                                                        _stmt_stack[-1].append(value_1292)
                                                        value_1293 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1257, value_1292)
                                                        _stmt_stack[-1].append(value_1293)
                                                        raise _Return(value_1293)
                                        value_1113()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1294 = local_t2p_l53_5fc9cb59f5_12
                                    value_1295 = value_1294 <= 5
                                    if value_1295:
                                        def value_1296():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1297 = "Սխալ թիվ․ պետք է բազմապատիկ լինի "
                                                value_1298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1297,))
                                                _stmt_stack[-1].append(value_1298)
                                                value_1299 = _Cell(value_1298)
                                                _stmt_stack[-1].append(value_1299)
                                                value_1300 = local_t2p_l51_495981ac44_6.get()
                                                _stmt_stack[-1].append(value_1300)
                                                value_1301 = _Cell(value_1300)
                                                _stmt_stack[-1].append(value_1301)
                                                value_1302 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1302)
                                                value_1303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1301, value_1302)
                                                _stmt_stack[-1].append(value_1303)
                                                value_1304 = _Cell(value_1303)
                                                _stmt_stack[-1].append(value_1304)
                                                value_1305 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1304)
                                                _stmt_stack[-1].append(value_1305)
                                                value_1306 = _Cell(value_1305)
                                                _stmt_stack[-1].append(value_1306)
                                                value_1307 = "-ի"
                                                value_1308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1307,))
                                                _stmt_stack[-1].append(value_1308)
                                                value_1309 = _Cell(value_1308)
                                                _stmt_stack[-1].append(value_1309)
                                                value_1310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1306, value_1309)
                                                _stmt_stack[-1].append(value_1310)
                                                value_1311 = _Cell(value_1310)
                                                _stmt_stack[-1].append(value_1311)
                                                value_1312 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1299, value_1311)
                                                _stmt_stack[-1].append(value_1312)
                                                raise _Return(value_1312)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1296()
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
                                    value_1313 = local_t2p_l53_5fc9cb59f5_12
                                    value_1314 = value_1313 <= 6
                                    if value_1314:
                                        def value_1315():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                value_1316 = "Չճանաչված բանալի"
                                                value_1317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1316,))
                                                _stmt_stack[-1].append(value_1317)
                                                value_1318 = _Cell(value_1317)
                                                _stmt_stack[-1].append(value_1318)
                                                value_1319 = local_t2p_l51_495981ac44_6.get()
                                                _stmt_stack[-1].append(value_1319)
                                                value_1320 = _Cell(value_1319)
                                                _stmt_stack[-1].append(value_1320)
                                                value_1321 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1321)
                                                value_1322 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1320, value_1321)
                                                _stmt_stack[-1].append(value_1322)
                                                value_1323 = _Cell(value_1322)
                                                _stmt_stack[-1].append(value_1323)
                                                value_1324 = _Cell("length")
                                                _stmt_stack[-1].append(value_1324)
                                                value_1325 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1323, value_1324)
                                                _stmt_stack[-1].append(value_1325)
                                                value_1326 = _Cell(value_1325)
                                                _stmt_stack[-1].append(value_1326)
                                                value_1327 = 1.0
                                                value_1328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1327,))
                                                _stmt_stack[-1].append(value_1328)
                                                value_1329 = _Cell(value_1328)
                                                _stmt_stack[-1].append(value_1329)
                                                value_1330 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1330)
                                                value_1331 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1326, value_1329, value_1330)
                                                value_1332 = value_1331
                                                value_1333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1332,))
                                                _stmt_stack[-1].append(value_1333)
                                                value_1334 = _Cell(value_1333)
                                                _stmt_stack[-1].append(value_1334)
                                                value_1335 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1334)
                                                if value_1335:
                                                    value_1337 = "ներ"
                                                    value_1338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1337,))
                                                    _stmt_stack[-1].append(value_1338)
                                                    value_1336 = value_1338
                                                else:
                                                    value_1339 = ""
                                                    value_1340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1339,))
                                                    _stmt_stack[-1].append(value_1340)
                                                    value_1336 = value_1340
                                                value_1341 = _Cell(value_1336)
                                                _stmt_stack[-1].append(value_1341)
                                                value_1342 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1341)
                                                _stmt_stack[-1].append(value_1342)
                                                value_1343 = _Cell(value_1342)
                                                _stmt_stack[-1].append(value_1343)
                                                value_1344 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1318, value_1343)
                                                _stmt_stack[-1].append(value_1344)
                                                value_1345 = _Cell(value_1344)
                                                _stmt_stack[-1].append(value_1345)
                                                value_1346 = ". "
                                                value_1347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1346,))
                                                _stmt_stack[-1].append(value_1347)
                                                value_1348 = _Cell(value_1347)
                                                _stmt_stack[-1].append(value_1348)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1349 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_1349)
                                                        value_1350 = _Cell(value_1349)
                                                        _stmt_stack[-1].append(value_1350)
                                                        value_1351 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1350)
                                                        _stmt_stack[-1].append(value_1351)
                                                        local_t2p_l113_2af19f2002_1351 = value_1351
                                                        _roots.scopes[-1].append(local_t2p_l113_2af19f2002_1351)
                                                    with _roots.heap.statement_context:
                                                        value_1353 = local_t2p_l113_2af19f2002_1351
                                                        value_1354 = _Cell(value_1353)
                                                        _stmt_stack[-1].append(value_1354)
                                                        value_1355 = "joinValues"
                                                        value_1356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1355,))
                                                        _stmt_stack[-1].append(value_1356)
                                                        value_1357 = _Cell(value_1356)
                                                        _stmt_stack[-1].append(value_1357)
                                                        value_1358 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1354, value_1357)
                                                        _stmt_stack[-1].append(value_1358)
                                                        local_t2p_l114_c1b047f1d0_1358 = value_1358
                                                        _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_1358)
                                                    with _roots.heap.statement_context:
                                                        value_1360 = local_t2p_l113_2af19f2002_1351
                                                        value_1361 = _Cell(value_1360)
                                                        _stmt_stack[-1].append(value_1361)
                                                        value_1362 = local_t2p_l114_c1b047f1d0_1358
                                                        value_1363 = _Cell(value_1362)
                                                        _stmt_stack[-1].append(value_1363)
                                                        value_1364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1361, value_1363)
                                                        _stmt_stack[-1].append(value_1364)
                                                        local_t2p_l115_7d3eede67d_1364 = value_1364
                                                        _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_1364)
                                                    value_1366 = local_t2p_l115_7d3eede67d_1364
                                                    value_1367 = _Cell(value_1366)
                                                    _stmt_stack[-1].append(value_1367)
                                                    value_1368 = local_t2p_l113_2af19f2002_1351
                                                    value_1369 = _Cell(value_1368)
                                                    _stmt_stack[-1].append(value_1369)
                                                    value_1370 = local_t2p_l114_c1b047f1d0_1358
                                                    value_1371 = _Cell(value_1370)
                                                    _stmt_stack[-1].append(value_1371)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1372 = local_t2p_l51_495981ac44_6.get()
                                                            _stmt_stack[-1].append(value_1372)
                                                            value_1373 = _Cell(value_1372)
                                                            _stmt_stack[-1].append(value_1373)
                                                            value_1374 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_1374)
                                                            value_1375 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1373, value_1374)
                                                            _stmt_stack[-1].append(value_1375)
                                                            value_1376 = _Cell(value_1375)
                                                            _stmt_stack[-1].append(value_1376)
                                                            value_1377 = ", "
                                                            value_1378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1377,))
                                                            _stmt_stack[-1].append(value_1378)
                                                            value_1379 = _Cell(value_1378)
                                                            _stmt_stack[-1].append(value_1379)
                                                            value_1380 = _roots.keep(_Vector([value_1376, value_1379], 2))
                                                            local_t2p_l116_1b5eaeac14_1380 = _roots.bind(_Cell(value_1380))
                                                        value_1382 = _roots.keep(local_t2p_l116_1b5eaeac14_1380)
                                                        value_1383 = value_1382
                                                    value_1384 = _Cell(value_1383)
                                                    _stmt_stack[-1].append(value_1384)
                                                    value_1385 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1367, value_1369, value_1371, value_1384)
                                                    _stmt_stack[-1].append(value_1385)
                                                    value_1386 = value_1385
                                                value_1387 = _Cell(value_1386)
                                                _stmt_stack[-1].append(value_1387)
                                                value_1388 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1387)
                                                _stmt_stack[-1].append(value_1388)
                                                value_1389 = _Cell(value_1388)
                                                _stmt_stack[-1].append(value_1389)
                                                value_1390 = ""
                                                value_1391 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1390,))
                                                _stmt_stack[-1].append(value_1391)
                                                value_1392 = _Cell(value_1391)
                                                _stmt_stack[-1].append(value_1392)
                                                value_1393 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1389, value_1392)
                                                _stmt_stack[-1].append(value_1393)
                                                value_1394 = _Cell(value_1393)
                                                _stmt_stack[-1].append(value_1394)
                                                value_1395 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1348, value_1394)
                                                _stmt_stack[-1].append(value_1395)
                                                value_1396 = _Cell(value_1395)
                                                _stmt_stack[-1].append(value_1396)
                                                value_1397 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1345, value_1396)
                                                _stmt_stack[-1].append(value_1397)
                                                raise _Return(value_1397)
                                        value_1315()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1398 = local_t2p_l53_5fc9cb59f5_12
                                    value_1399 = value_1398 <= 7
                                    if value_1399:
                                        def value_1400():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                value_1401 = "Սխալ բանալի "
                                                value_1402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1401,))
                                                _stmt_stack[-1].append(value_1402)
                                                value_1403 = _Cell(value_1402)
                                                _stmt_stack[-1].append(value_1403)
                                                value_1404 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:146")
                                                _stmt_stack[-1].append(value_1404)
                                                value_1405 = _Cell("withDefiniteArticle")
                                                _stmt_stack[-1].append(value_1405)
                                                value_1406 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_1406)
                                                value_1407 = _Cell("function withDefiniteArticle(word) {\n    if (!word)\n        return \"\";\n    const vowels = [\"ա\", \"ե\", \"ը\", \"ի\", \"ո\", \"ու\", \"օ\"];\n    const lastChar = word[word.length - 1];\n    return word + (vowels.includes(lastChar) ? \"ն\" : \"ը\");\n}")
                                                _stmt_stack[-1].append(value_1407)
                                                value_1408 = _Cell(True)
                                                _stmt_stack[-1].append(value_1408)
                                                value_1409 = _Cell(True)
                                                _stmt_stack[-1].append(value_1409)
                                                def value_1410():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_1410()
                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8), (state, ))
                                                value_1411 = _roots.keep(value_1410())
                                                value_1412 = _Cell(value_1411)
                                                _stmt_stack[-1].append(value_1412)
                                                value_1413 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1404, value_1405, value_1406, value_1407, value_1408, value_1409, value_1412)
                                                _stmt_stack[-1].append(value_1413)
                                                value_1414 = _Cell(value_1413)
                                                _stmt_stack[-1].append(value_1414)
                                                value_1415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1415)
                                                value_1416 = _Cell(value_1415)
                                                _stmt_stack[-1].append(value_1416)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1417 = local_t2p_l51_495981ac44_6.get()
                                                        _stmt_stack[-1].append(value_1417)
                                                        value_1418 = _Cell(value_1417)
                                                        _stmt_stack[-1].append(value_1418)
                                                        value_1419 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1419)
                                                        value_1420 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1418, value_1419)
                                                        _stmt_stack[-1].append(value_1420)
                                                        value_1421 = _Cell(value_1420)
                                                        _stmt_stack[-1].append(value_1421)
                                                        value_1422 = _roots.keep(_Vector([value_1421], 1))
                                                        local_t2p_l117_eddef7ff3e_1422 = _roots.bind(_Cell(value_1422))
                                                    value_1424 = _roots.keep(local_t2p_l117_eddef7ff3e_1422)
                                                    value_1425 = value_1424
                                                value_1426 = _Cell(value_1425)
                                                _stmt_stack[-1].append(value_1426)
                                                value_1427 = _Cell("withDefiniteArticle")
                                                _stmt_stack[-1].append(value_1427)
                                                value_1428 = _Cell(True)
                                                _stmt_stack[-1].append(value_1428)
                                                value_1429 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1414, value_1416, value_1426, value_1427, value_1428)
                                                _stmt_stack[-1].append(value_1429)
                                                value_1430 = _Cell(value_1429)
                                                _stmt_stack[-1].append(value_1430)
                                                value_1431 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1430)
                                                _stmt_stack[-1].append(value_1431)
                                                value_1432 = _Cell(value_1431)
                                                _stmt_stack[-1].append(value_1432)
                                                value_1433 = "-ում"
                                                value_1434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1433,))
                                                _stmt_stack[-1].append(value_1434)
                                                value_1435 = _Cell(value_1434)
                                                _stmt_stack[-1].append(value_1435)
                                                value_1436 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1432, value_1435)
                                                _stmt_stack[-1].append(value_1436)
                                                value_1437 = _Cell(value_1436)
                                                _stmt_stack[-1].append(value_1437)
                                                value_1438 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1403, value_1437)
                                                _stmt_stack[-1].append(value_1438)
                                                raise _Return(value_1438)
                                        value_1400()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1439 = local_t2p_l53_5fc9cb59f5_12
                                    value_1440 = value_1439 <= 8
                                    if value_1440:
                                        def value_1441():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1442 = "Սխալ մուտքագրում"
                                                value_1443 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1442,))
                                                _stmt_stack[-1].append(value_1443)
                                                raise _Return(value_1443)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1441()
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
                                    value_1444 = local_t2p_l53_5fc9cb59f5_12
                                    value_1445 = value_1444 <= 9
                                    if value_1445:
                                        def value_1446():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            with _roots.heap.statement_context:
                                                value_1447 = "Սխալ արժեք "
                                                value_1448 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1447,))
                                                _stmt_stack[-1].append(value_1448)
                                                value_1449 = _Cell(value_1448)
                                                _stmt_stack[-1].append(value_1449)
                                                value_1450 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_locales_hy_js:146")
                                                _stmt_stack[-1].append(value_1450)
                                                value_1451 = _Cell("withDefiniteArticle")
                                                _stmt_stack[-1].append(value_1451)
                                                value_1452 = _Cell(1.0)
                                                _stmt_stack[-1].append(value_1452)
                                                value_1453 = _Cell("function withDefiniteArticle(word) {\n    if (!word)\n        return \"\";\n    const vowels = [\"ա\", \"ե\", \"ը\", \"ի\", \"ո\", \"ու\", \"օ\"];\n    const lastChar = word[word.length - 1];\n    return word + (vowels.includes(lastChar) ? \"ն\" : \"ը\");\n}")
                                                _stmt_stack[-1].append(value_1453)
                                                value_1454 = _Cell(True)
                                                _stmt_stack[-1].append(value_1454)
                                                value_1455 = _Cell(True)
                                                _stmt_stack[-1].append(value_1455)
                                                def value_1456():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_1456()
                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_164a6b92f8), (state, ))
                                                value_1457 = _roots.keep(value_1456())
                                                value_1458 = _Cell(value_1457)
                                                _stmt_stack[-1].append(value_1458)
                                                value_1459 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1450, value_1451, value_1452, value_1453, value_1454, value_1455, value_1458)
                                                _stmt_stack[-1].append(value_1459)
                                                value_1460 = _Cell(value_1459)
                                                _stmt_stack[-1].append(value_1460)
                                                value_1461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1461)
                                                value_1462 = _Cell(value_1461)
                                                _stmt_stack[-1].append(value_1462)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1463 = local_t2p_l51_495981ac44_6.get()
                                                        _stmt_stack[-1].append(value_1463)
                                                        value_1464 = _Cell(value_1463)
                                                        _stmt_stack[-1].append(value_1464)
                                                        value_1465 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1465)
                                                        value_1466 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1464, value_1465)
                                                        _stmt_stack[-1].append(value_1466)
                                                        value_1467 = _Cell(value_1466)
                                                        _stmt_stack[-1].append(value_1467)
                                                        value_1468 = _roots.keep(_Vector([value_1467], 1))
                                                        local_t2p_l118_0f6ac37989_1468 = _roots.bind(_Cell(value_1468))
                                                    value_1470 = _roots.keep(local_t2p_l118_0f6ac37989_1468)
                                                    value_1471 = value_1470
                                                value_1472 = _Cell(value_1471)
                                                _stmt_stack[-1].append(value_1472)
                                                value_1473 = _Cell("withDefiniteArticle")
                                                _stmt_stack[-1].append(value_1473)
                                                value_1474 = _Cell(True)
                                                _stmt_stack[-1].append(value_1474)
                                                value_1475 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1460, value_1462, value_1472, value_1473, value_1474)
                                                _stmt_stack[-1].append(value_1475)
                                                value_1476 = _Cell(value_1475)
                                                _stmt_stack[-1].append(value_1476)
                                                value_1477 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1476)
                                                _stmt_stack[-1].append(value_1477)
                                                value_1478 = _Cell(value_1477)
                                                _stmt_stack[-1].append(value_1478)
                                                value_1479 = "-ում"
                                                value_1480 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1479,))
                                                _stmt_stack[-1].append(value_1480)
                                                value_1481 = _Cell(value_1480)
                                                _stmt_stack[-1].append(value_1481)
                                                value_1482 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1478, value_1481)
                                                _stmt_stack[-1].append(value_1482)
                                                value_1483 = _Cell(value_1482)
                                                _stmt_stack[-1].append(value_1483)
                                                value_1484 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1449, value_1483)
                                                _stmt_stack[-1].append(value_1484)
                                                raise _Return(value_1484)
                                        value_1446()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1485 = local_t2p_l53_5fc9cb59f5_12
                                    value_1486 = value_1485 <= 10
                                    if value_1486:
                                        def value_1487():
                                            nonlocal local_t2p_l53_5fc9cb59f5_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1488 = "Սխալ մուտքագրում"
                                                value_1489 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1488,))
                                                _stmt_stack[-1].append(value_1489)
                                                raise _Return(value_1489)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1487()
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
                            except _Thrown as value_15:
                                if value_15.type_key == "_exception_f29552e08d39e3":
                                    with _roots.heap.scope_context:
                                        local_t2p_l119_ee62bc8e3f_1489 = _roots.bind(_Cell(value_15.value))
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
            _stmt_stack.append([])
            try:
                value_1491 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1491)
                raise _Return(value_1491)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b(state, local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, local_t2p_l125_dfc203f750_5, local_t2p_l126_a538c967b7_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b = True
    with state._heap.frame(state, (local_t2p_l120_83e9545801_0, local_t2p_l121_e79894b9e9_1, local_t2p_l122_6062ad4e09_2, local_t2p_l123_b768544202_3, local_t2p_l124_90f030d837_4, local_t2p_l125_dfc203f750_5, local_t2p_l126_a538c967b7_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l120_83e9545801_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l121_e79894b9e9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l122_6062ad4e09_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l126_a538c967b7_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l123_b768544202_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l124_90f030d837_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l126_a538c967b7_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_49bd3449c0(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a6177d7861 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a6177d7861(state, local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a6177d7861"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6177d7861, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6177d7861:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a6177d7861 = True
    with state._heap.frame(state, (local_t2p_l127_ca7e0756c7_0, local_t2p_l128_3a025aedb1_1, local_t2p_l129_56603719a4_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("getSizing")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l130_57da4bd172_6 = value_6
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l130_57da4bd172_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("Sizable")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l131_8161343142_15 = value_15
                _roots.scopes[-1].append(local_t2p_l131_8161343142_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("FormatDictionary")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l132_5f21fb8a24_19 = value_19
                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("TypeDictionary")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l133_93c8fd8dd5_23 = value_23
                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l130_57da4bd172_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("getSizing")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l131_8161343142_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_6da5ec07ce), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_27, value_28, value_29, value_30, value_31, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l131_8161343142_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l134_a802cd0be7_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l134_a802cd0be7_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("string")
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l135_096085a258_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l135_096085a258_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l135_096085a258_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("unit")
                                _stmt_stack[-1].append(value_53)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_54 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_54)
                                        local_t2p_l136_ae846fa7aa_54 = value_54
                                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_54)
                                    with _roots.heap.statement_context:
                                        value_56 = local_t2p_l136_ae846fa7aa_54
                                        value_57 = _Cell(value_56)
                                        _stmt_stack[-1].append(value_57)
                                        value_58 = _Cell("one")
                                        _stmt_stack[-1].append(value_58)
                                        value_59 = "նշան"
                                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                        _stmt_stack[-1].append(value_60)
                                        value_61 = _Cell(value_60)
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_57, value_58, value_61)
                                    with _roots.heap.statement_context:
                                        value_63 = local_t2p_l136_ae846fa7aa_54
                                        value_64 = _Cell(value_63)
                                        _stmt_stack[-1].append(value_64)
                                        value_65 = _Cell("many")
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = "նշաններ"
                                        value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                                        _stmt_stack[-1].append(value_67)
                                        value_68 = _Cell(value_67)
                                        _stmt_stack[-1].append(value_68)
                                        value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_64, value_65, value_68)
                                    value_70 = local_t2p_l136_ae846fa7aa_54
                                    value_71 = value_70
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_52, value_53, value_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l135_096085a258_49
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("verb")
                                _stmt_stack[-1].append(value_76)
                                value_77 = "ունենալ"
                                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_75, value_76, value_79)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_81 = local_t2p_l135_096085a258_49
                            value_82 = value_81
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l134_a802cd0be7_44
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = _Cell("file")
                        _stmt_stack[-1].append(value_87)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_88 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_88)
                                local_t2p_l137_81d478ef98_88 = value_88
                                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_88)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l137_81d478ef98_88
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell("unit")
                                _stmt_stack[-1].append(value_92)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_93 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_93)
                                        local_t2p_l138_ca7e7b6362_93 = value_93
                                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_93)
                                    with _roots.heap.statement_context:
                                        value_95 = local_t2p_l138_ca7e7b6362_93
                                        value_96 = _Cell(value_95)
                                        _stmt_stack[-1].append(value_96)
                                        value_97 = _Cell("one")
                                        _stmt_stack[-1].append(value_97)
                                        value_98 = "բայթ"
                                        value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = _Cell(value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_96, value_97, value_100)
                                    with _roots.heap.statement_context:
                                        value_102 = local_t2p_l138_ca7e7b6362_93
                                        value_103 = _Cell(value_102)
                                        _stmt_stack[-1].append(value_103)
                                        value_104 = _Cell("many")
                                        _stmt_stack[-1].append(value_104)
                                        value_105 = "բայթեր"
                                        value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_105,))
                                        _stmt_stack[-1].append(value_106)
                                        value_107 = _Cell(value_106)
                                        _stmt_stack[-1].append(value_107)
                                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_103, value_104, value_107)
                                    value_109 = local_t2p_l138_ca7e7b6362_93
                                    value_110 = value_109
                                value_111 = _Cell(value_110)
                                _stmt_stack[-1].append(value_111)
                                value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_111)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_113 = local_t2p_l137_81d478ef98_88
                                value_114 = _Cell(value_113)
                                _stmt_stack[-1].append(value_114)
                                value_115 = _Cell("verb")
                                _stmt_stack[-1].append(value_115)
                                value_116 = "ունենալ"
                                value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_116,))
                                _stmt_stack[-1].append(value_117)
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_114, value_115, value_118)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_120 = local_t2p_l137_81d478ef98_88
                            value_121 = value_120
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_122)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_124 = local_t2p_l134_a802cd0be7_44
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell("array")
                        _stmt_stack[-1].append(value_126)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_127 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_127)
                                local_t2p_l139_5521bc3a57_127 = value_127
                                _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_127)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_129 = local_t2p_l139_5521bc3a57_127
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = _Cell("unit")
                                _stmt_stack[-1].append(value_131)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_132 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_132)
                                        local_t2p_l140_e536a2cffc_132 = value_132
                                        _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_132)
                                    with _roots.heap.statement_context:
                                        value_134 = local_t2p_l140_e536a2cffc_132
                                        value_135 = _Cell(value_134)
                                        _stmt_stack[-1].append(value_135)
                                        value_136 = _Cell("one")
                                        _stmt_stack[-1].append(value_136)
                                        value_137 = "տարր"
                                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = _Cell(value_138)
                                        _stmt_stack[-1].append(value_139)
                                        value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_135, value_136, value_139)
                                    with _roots.heap.statement_context:
                                        value_141 = local_t2p_l140_e536a2cffc_132
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = _Cell("many")
                                        _stmt_stack[-1].append(value_143)
                                        value_144 = "տարրեր"
                                        value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_144,))
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _Cell(value_145)
                                        _stmt_stack[-1].append(value_146)
                                        value_147 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_142, value_143, value_146)
                                    value_148 = local_t2p_l140_e536a2cffc_132
                                    value_149 = value_148
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_130, value_131, value_150)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_152 = local_t2p_l139_5521bc3a57_127
                                value_153 = _Cell(value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell("verb")
                                _stmt_stack[-1].append(value_154)
                                value_155 = "ունենալ"
                                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_153, value_154, value_157)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_159 = local_t2p_l139_5521bc3a57_127
                            value_160 = value_159
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_161)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_163 = local_t2p_l134_a802cd0be7_44
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("set")
                        _stmt_stack[-1].append(value_165)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_166 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_166)
                                local_t2p_l141_870182163f_166 = value_166
                                _roots.scopes[-1].append(local_t2p_l141_870182163f_166)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_168 = local_t2p_l141_870182163f_166
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell("unit")
                                _stmt_stack[-1].append(value_170)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_171 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_171)
                                        local_t2p_l142_7614050236_171 = value_171
                                        _roots.scopes[-1].append(local_t2p_l142_7614050236_171)
                                    with _roots.heap.statement_context:
                                        value_173 = local_t2p_l142_7614050236_171
                                        value_174 = _Cell(value_173)
                                        _stmt_stack[-1].append(value_174)
                                        value_175 = _Cell("one")
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = "տարր"
                                        value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_174, value_175, value_178)
                                    with _roots.heap.statement_context:
                                        value_180 = local_t2p_l142_7614050236_171
                                        value_181 = _Cell(value_180)
                                        _stmt_stack[-1].append(value_181)
                                        value_182 = _Cell("many")
                                        _stmt_stack[-1].append(value_182)
                                        value_183 = "տարրեր"
                                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _Cell(value_184)
                                        _stmt_stack[-1].append(value_185)
                                        value_186 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_181, value_182, value_185)
                                    value_187 = local_t2p_l142_7614050236_171
                                    value_188 = value_187
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_169, value_170, value_189)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_191 = local_t2p_l141_870182163f_166
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell("verb")
                                _stmt_stack[-1].append(value_193)
                                value_194 = "ունենալ"
                                value_195 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_194,))
                                _stmt_stack[-1].append(value_195)
                                value_196 = _Cell(value_195)
                                _stmt_stack[-1].append(value_196)
                                value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_192, value_193, value_196)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_198 = local_t2p_l141_870182163f_166
                            value_199 = value_198
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_164, value_165, value_200)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l134_a802cd0be7_44
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell("map")
                        _stmt_stack[-1].append(value_204)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_205 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_205)
                                local_t2p_l143_6d81c35155_205 = value_205
                                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_205)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_207 = local_t2p_l143_6d81c35155_205
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = _Cell("unit")
                                _stmt_stack[-1].append(value_209)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_210 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                        _stmt_stack[-1].append(value_210)
                                        local_t2p_l144_afba9a0f90_210 = value_210
                                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_210)
                                    with _roots.heap.statement_context:
                                        value_212 = local_t2p_l144_afba9a0f90_210
                                        value_213 = _Cell(value_212)
                                        _stmt_stack[-1].append(value_213)
                                        value_214 = _Cell("one")
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = "տարր"
                                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _Cell(value_216)
                                        _stmt_stack[-1].append(value_217)
                                        value_218 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_213, value_214, value_217)
                                    with _roots.heap.statement_context:
                                        value_219 = local_t2p_l144_afba9a0f90_210
                                        value_220 = _Cell(value_219)
                                        _stmt_stack[-1].append(value_220)
                                        value_221 = _Cell("many")
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = "տարրեր"
                                        value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                        _stmt_stack[-1].append(value_223)
                                        value_224 = _Cell(value_223)
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_220, value_221, value_224)
                                    value_226 = local_t2p_l144_afba9a0f90_210
                                    value_227 = value_226
                                value_228 = _Cell(value_227)
                                _stmt_stack[-1].append(value_228)
                                value_229 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_208, value_209, value_228)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_230 = local_t2p_l143_6d81c35155_205
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = _Cell("verb")
                                _stmt_stack[-1].append(value_232)
                                value_233 = "ունենալ"
                                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                                _stmt_stack[-1].append(value_234)
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_231, value_232, value_235)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_237 = local_t2p_l143_6d81c35155_205
                            value_238 = value_237
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_203, value_204, value_239)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_241 = local_t2p_l134_a802cd0be7_44
                    value_242 = value_241
                value_243 = _Cell(value_242)
                _stmt_stack[-1].append(value_243)
                value_244 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_243)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_245 = local_t2p_l132_5f21fb8a24_19
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_247 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_247)
                        local_t2p_l145_0cd52f4c23_247 = value_247
                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_247)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_249 = local_t2p_l145_0cd52f4c23_247
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell("regex")
                        _stmt_stack[-1].append(value_251)
                        value_252 = "մուտք"
                        value_253 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_252,))
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_250, value_251, value_254)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_256 = local_t2p_l145_0cd52f4c23_247
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell("email")
                        _stmt_stack[-1].append(value_258)
                        value_259 = "էլ. հասցե"
                        value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_257, value_258, value_261)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_263 = local_t2p_l145_0cd52f4c23_247
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell("url")
                        _stmt_stack[-1].append(value_265)
                        value_266 = "URL"
                        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_264, value_265, value_268)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_270 = local_t2p_l145_0cd52f4c23_247
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell("emoji")
                        _stmt_stack[-1].append(value_272)
                        value_273 = "էմոջի"
                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_271, value_272, value_275)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_277 = local_t2p_l145_0cd52f4c23_247
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell("uuid")
                        _stmt_stack[-1].append(value_279)
                        value_280 = "UUID"
                        value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_280,))
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_278, value_279, value_282)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_284 = local_t2p_l145_0cd52f4c23_247
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_286)
                        value_287 = "UUIDv4"
                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_285, value_286, value_289)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_291 = local_t2p_l145_0cd52f4c23_247
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_293)
                        value_294 = "UUIDv6"
                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_292, value_293, value_296)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_298 = local_t2p_l145_0cd52f4c23_247
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_300)
                        value_301 = "nanoid"
                        value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_301,))
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_299, value_300, value_303)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_305 = local_t2p_l145_0cd52f4c23_247
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell("guid")
                        _stmt_stack[-1].append(value_307)
                        value_308 = "GUID"
                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_308,))
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_306, value_307, value_310)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_312 = local_t2p_l145_0cd52f4c23_247
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell("cuid")
                        _stmt_stack[-1].append(value_314)
                        value_315 = "cuid"
                        value_316 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_315,))
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_313, value_314, value_317)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l145_0cd52f4c23_247
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_321)
                        value_322 = "cuid2"
                        value_323 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_322,))
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_320, value_321, value_324)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_326 = local_t2p_l145_0cd52f4c23_247
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell("ulid")
                        _stmt_stack[-1].append(value_328)
                        value_329 = "ULID"
                        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_329,))
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_327, value_328, value_331)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_333 = local_t2p_l145_0cd52f4c23_247
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell("xid")
                        _stmt_stack[-1].append(value_335)
                        value_336 = "XID"
                        value_337 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_336,))
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_334, value_335, value_338)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_340 = local_t2p_l145_0cd52f4c23_247
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_342)
                        value_343 = "KSUID"
                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_341, value_342, value_345)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_347 = local_t2p_l145_0cd52f4c23_247
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell("datetime")
                        _stmt_stack[-1].append(value_349)
                        value_350 = "ISO ամսաթիվ և ժամ"
                        value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_350,))
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_348, value_349, value_352)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_354 = local_t2p_l145_0cd52f4c23_247
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell("date")
                        _stmt_stack[-1].append(value_356)
                        value_357 = "ISO ամսաթիվ"
                        value_358 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_357,))
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_355, value_356, value_359)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_361 = local_t2p_l145_0cd52f4c23_247
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell("time")
                        _stmt_stack[-1].append(value_363)
                        value_364 = "ISO ժամ"
                        value_365 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_364,))
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_362, value_363, value_366)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_368 = local_t2p_l145_0cd52f4c23_247
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell("duration")
                        _stmt_stack[-1].append(value_370)
                        value_371 = "ISO տևողություն"
                        value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_369, value_370, value_373)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_375 = local_t2p_l145_0cd52f4c23_247
                        value_376 = _Cell(value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_377)
                        value_378 = "IPv4 հասցե"
                        value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_378,))
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_376, value_377, value_380)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_382 = local_t2p_l145_0cd52f4c23_247
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_384)
                        value_385 = "IPv6 հասցե"
                        value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_383, value_384, value_387)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_389 = local_t2p_l145_0cd52f4c23_247
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell("mac")
                        _stmt_stack[-1].append(value_391)
                        value_392 = "MAC հասցե"
                        value_393 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_392,))
                        _stmt_stack[-1].append(value_393)
                        value_394 = _Cell(value_393)
                        _stmt_stack[-1].append(value_394)
                        value_395 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_390, value_391, value_394)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_396 = local_t2p_l145_0cd52f4c23_247
                        value_397 = _Cell(value_396)
                        _stmt_stack[-1].append(value_397)
                        value_398 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_398)
                        value_399 = "IPv4 միջակայք"
                        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_399,))
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_397, value_398, value_401)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_403 = local_t2p_l145_0cd52f4c23_247
                        value_404 = _Cell(value_403)
                        _stmt_stack[-1].append(value_404)
                        value_405 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_405)
                        value_406 = "IPv6 միջակայք"
                        value_407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_406,))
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
                        value_410 = local_t2p_l145_0cd52f4c23_247
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = _Cell("base64")
                        _stmt_stack[-1].append(value_412)
                        value_413 = "base64 ձևաչափով տող"
                        value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_411, value_412, value_415)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_417 = local_t2p_l145_0cd52f4c23_247
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = _Cell("base64url")
                        _stmt_stack[-1].append(value_419)
                        value_420 = "base64url ձևաչափով տող"
                        value_421 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_420,))
                        _stmt_stack[-1].append(value_421)
                        value_422 = _Cell(value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_418, value_419, value_422)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_424 = local_t2p_l145_0cd52f4c23_247
                        value_425 = _Cell(value_424)
                        _stmt_stack[-1].append(value_425)
                        value_426 = _Cell("json_string")
                        _stmt_stack[-1].append(value_426)
                        value_427 = "JSON տող"
                        value_428 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_427,))
                        _stmt_stack[-1].append(value_428)
                        value_429 = _Cell(value_428)
                        _stmt_stack[-1].append(value_429)
                        value_430 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_425, value_426, value_429)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_431 = local_t2p_l145_0cd52f4c23_247
                        value_432 = _Cell(value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell("e164")
                        _stmt_stack[-1].append(value_433)
                        value_434 = "E.164 համար"
                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                        _stmt_stack[-1].append(value_435)
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_432, value_433, value_436)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_438 = local_t2p_l145_0cd52f4c23_247
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_440)
                        value_441 = "կրեդիտ քարտի համար"
                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                        _stmt_stack[-1].append(value_442)
                        value_443 = _Cell(value_442)
                        _stmt_stack[-1].append(value_443)
                        value_444 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_439, value_440, value_443)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_445 = local_t2p_l145_0cd52f4c23_247
                        value_446 = _Cell(value_445)
                        _stmt_stack[-1].append(value_446)
                        value_447 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_447)
                        value_448 = "արժույթի կոդ"
                        value_449 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_448,))
                        _stmt_stack[-1].append(value_449)
                        value_450 = _Cell(value_449)
                        _stmt_stack[-1].append(value_450)
                        value_451 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_446, value_447, value_450)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_452 = local_t2p_l145_0cd52f4c23_247
                        value_453 = _Cell(value_452)
                        _stmt_stack[-1].append(value_453)
                        value_454 = _Cell("iban")
                        _stmt_stack[-1].append(value_454)
                        value_455 = "IBAN"
                        value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_455,))
                        _stmt_stack[-1].append(value_456)
                        value_457 = _Cell(value_456)
                        _stmt_stack[-1].append(value_457)
                        value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_453, value_454, value_457)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_459 = local_t2p_l145_0cd52f4c23_247
                        value_460 = _Cell(value_459)
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell("jwt")
                        _stmt_stack[-1].append(value_461)
                        value_462 = "JWT"
                        value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_462,))
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_460, value_461, value_464)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_466 = local_t2p_l145_0cd52f4c23_247
                        value_467 = _Cell(value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_468)
                        value_469 = "մուտք"
                        value_470 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_469,))
                        _stmt_stack[-1].append(value_470)
                        value_471 = _Cell(value_470)
                        _stmt_stack[-1].append(value_471)
                        value_472 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_467, value_468, value_471)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_473 = local_t2p_l145_0cd52f4c23_247
                    value_474 = value_473
                value_475 = _Cell(value_474)
                _stmt_stack[-1].append(value_475)
                value_476 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_246, value_475)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_477 = local_t2p_l133_93c8fd8dd5_23
                value_478 = _Cell(value_477)
                _stmt_stack[-1].append(value_478)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_479 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_479)
                        local_t2p_l146_e0c98ecf34_479 = value_479
                        _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_479)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_481 = local_t2p_l146_e0c98ecf34_479
                        value_482 = _Cell(value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell("nan")
                        _stmt_stack[-1].append(value_483)
                        value_484 = "NaN"
                        value_485 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_484,))
                        _stmt_stack[-1].append(value_485)
                        value_486 = _Cell(value_485)
                        _stmt_stack[-1].append(value_486)
                        value_487 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_482, value_483, value_486)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_488 = local_t2p_l146_e0c98ecf34_479
                        value_489 = _Cell(value_488)
                        _stmt_stack[-1].append(value_489)
                        value_490 = _Cell("number")
                        _stmt_stack[-1].append(value_490)
                        value_491 = "թիվ"
                        value_492 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_491,))
                        _stmt_stack[-1].append(value_492)
                        value_493 = _Cell(value_492)
                        _stmt_stack[-1].append(value_493)
                        value_494 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_489, value_490, value_493)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_495 = local_t2p_l146_e0c98ecf34_479
                        value_496 = _Cell(value_495)
                        _stmt_stack[-1].append(value_496)
                        value_497 = _Cell("array")
                        _stmt_stack[-1].append(value_497)
                        value_498 = "զանգված"
                        value_499 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_498,))
                        _stmt_stack[-1].append(value_499)
                        value_500 = _Cell(value_499)
                        _stmt_stack[-1].append(value_500)
                        value_501 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_496, value_497, value_500)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_502 = local_t2p_l146_e0c98ecf34_479
                    value_503 = value_502
                value_504 = _Cell(value_503)
                _stmt_stack[-1].append(value_504)
                value_505 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_478, value_504)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_506 = _Cell("")
                _stmt_stack[-1].append(value_506)
                value_507 = _Cell(1.0)
                _stmt_stack[-1].append(value_507)
                value_508 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `Սխալ մուտքագրում․ սպասվում էր instanceof ${issue.expected}, ստացվել է ${received}`;\n                }\n                return `Սխալ մուտքագրում․ սպասվում էր ${expected}, ստացվել է ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Սխալ մուտքագրում․ սպասվում էր ${util.stringifyPrimitive(issue.values[1])}`;\n                return `Սխալ տարբերակ․ սպասվում էր հետևյալներից մեկը՝ ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const maxValue = Number(issue.maximum);\n                    const unit = getArmenianPlural(maxValue, sizing.unit.one, sizing.unit.many);\n                    return `Չափազանց մեծ արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin ?? \"արժեք\")} կունենա ${adj}${issue.maximum.toString()} ${unit}`;\n                }\n                return `Չափազանց մեծ արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin ?? \"արժեք\")} լինի ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    const minValue = Number(issue.minimum);\n                    const unit = getArmenianPlural(minValue, sizing.unit.one, sizing.unit.many);\n                    return `Չափազանց փոքր արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin)} կունենա ${adj}${issue.minimum.toString()} ${unit}`;\n                }\n                return `Չափազանց փոքր արժեք․ սպասվում է, որ ${withDefiniteArticle(issue.origin)} լինի ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Սխալ տող․ պետք է սկսվի \"${_issue.prefix}\"-ով`;\n                if (_issue.format === \"ends_with\")\n                    return `Սխալ տող․ պետք է ավարտվի \"${_issue.suffix}\"-ով`;\n                if (_issue.format === \"includes\")\n                    return `Սխալ տող․ պետք է պարունակի \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Սխալ տող․ պետք է համապատասխանի ${_issue.pattern} ձևաչափին`;\n                return `Սխալ ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `Սխալ թիվ․ պետք է բազմապատիկ լինի ${issue.divisor}-ի`;\n            case \"unrecognized_keys\":\n                return `Չճանաչված բանալի${issue.keys.length > 1 ? \"ներ\" : \"\"}. ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `Սխալ բանալի ${withDefiniteArticle(issue.origin)}-ում`;\n            case \"invalid_union\":\n                return \"Սխալ մուտքագրում\";\n            case \"invalid_element\":\n                return `Սխալ արժեք ${withDefiniteArticle(issue.origin)}-ում`;\n            default:\n                return `Սխալ մուտքագրում`;\n        }\n    }")
                _stmt_stack[-1].append(value_508)
                value_509 = _Cell(False)
                _stmt_stack[-1].append(value_509)
                value_510 = _Cell(True)
                _stmt_stack[-1].append(value_510)
                value_511 = local_t2p_l130_57da4bd172_6
                value_512 = _Cell(value_511)
                _stmt_stack[-1].append(value_512)
                value_513 = local_t2p_l132_5f21fb8a24_19
                value_514 = _Cell(value_513)
                _stmt_stack[-1].append(value_514)
                value_515 = local_t2p_l133_93c8fd8dd5_23
                value_516 = _Cell(value_515)
                _stmt_stack[-1].append(value_516)
                def value_517(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_518 = capture0.get()
                        value_519 = _Cell(value_518)
                        value_520 = capture1.get()
                        value_521 = _Cell(value_520)
                        value_522 = capture2.get()
                        value_523 = _Cell(value_522)
                        return value_517(value_519, value_521, value_523)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3a829ef53b), (state, capture0, capture1, capture2,))
                value_524 = _roots.keep(value_517(value_512, value_514, value_516))
                value_525 = _Cell(value_524)
                _stmt_stack[-1].append(value_525)
                value_526 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_506, value_507, value_508, value_509, value_510, value_525)
                _stmt_stack[-1].append(value_526)
                _roots.operands[0].append(value_526)
                return value_526
            except (_Return, _Thrown) as _stmt_error:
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
                value_527 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_527)
                return value_527
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_7f4f0cfc65(state, local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7f4f0cfc65"
    with state._heap.frame(state, (local_t2p_l147_f90dc91665_0, local_t2p_l148_6d4368a803_1, local_t2p_l149_a3697c3e83_2, local_t2p_l150_e87f8ce08f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l150_e87f8ce08f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l147_f90dc91665_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l148_6d4368a803_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_a6177d7861(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fbac4ff645 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fbac4ff645(state, local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1, local_t2p_l153_32630c5be0_2, local_t2p_l154_d6377fcd0c_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fbac4ff645"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbac4ff645, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbac4ff645:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fbac4ff645 = True
    with state._heap.frame(state, (local_t2p_l151_9fc4f6207a_0, local_t2p_l152_3241db987f_1, local_t2p_l153_32630c5be0_2, local_t2p_l154_d6377fcd0c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l155_a896252f35_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l155_a896252f35_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_53a5de8744.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("error")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l156_cfe87aebb9_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l156_cfe87aebb9_17)
                            value_20 = value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("error")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_21, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_8, value_9, value_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l155_a896252f35_5
                    value_28 = value_27
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1153fb1671(state, local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, local_t2p_l159_6525af1b89_2, local_t2p_l160_dba3228c45_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1153fb1671"
    with state._heap.frame(state, (local_t2p_l157_50fb04dc1b_0, local_t2p_l158_d72a5b5a82_1, local_t2p_l159_6525af1b89_2, local_t2p_l160_dba3228c45_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l160_dba3228c45_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l157_50fb04dc1b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l158_d72a5b5a82_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l159_6525af1b89_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_fbac4ff645(state, value_6, value_8, value_10, value_12)
                _stmt_stack[-1].append(value_13)
                _roots.operands[0].append(value_13)
                return value_13
            except (_Return, _Thrown) as _stmt_error:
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

def fn____npm_cache_packages_e149b34141797f1bdf_440520c26a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_440520c26a"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_51746a24df(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_51746a24df"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8b9a695e6f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed18bef8a9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed18bef8a9(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed18bef8a9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed18bef8a9, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed18bef8a9:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed18bef8a9 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_58a1d0c03d), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_4c3d077979), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_5e22415719.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_bee3ff3e99), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_79c7e422bb(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_79c7e422bb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_79c7e422bb), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80f32afe7b = False
def fn____npm_cache_packages_e149b34141797f1bdf_80f32afe7b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80f32afe7b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80f32afe7b, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80f32afe7b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80f32afe7b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("error")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44894f3ac3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_44894f3ac3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44894f3ac3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44894f3ac3, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44894f3ac3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44894f3ac3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("default")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function () {\n    return {\n        localeError: error(),\n    };\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_1153fb1671(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1153fb1671, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1153fb1671), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, value_1, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_88b6c90f9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_88b6c90f9f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_88b6c90f9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_88b6c90f9f, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_88b6c90f9f:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_88b6c90f9f = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_2e3a0e0e2b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2e3a0e0e2b"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_ed18bef8a9(state)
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
