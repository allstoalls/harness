# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zustand._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zustand import _values as _storage
_linked_fn____npm_cache_packages_087394cbb9aede56c3_1ea879556d = False
def fn____npm_cache_packages_087394cbb9aede56c3_1ea879556d(state, local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, local_t2p_l27_bbe1d21ecf_4, local_t2p_l28_fa5f01525c_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_1ea879556d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_1ea879556d, unit_88a0b801dd28, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_1ea879556d:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_1ea879556d = True
    with state._heap.frame(state, (local_t2p_l23_70c7383ef8_0, local_t2p_l24_80c640f929_1, local_t2p_l25_e68f9c066f_2, local_t2p_l26_3953cfda15_3, local_t2p_l27_bbe1d21ecf_4, local_t2p_l28_fa5f01525c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l23_70c7383ef8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l24_80c640f929_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l28_fa5f01525c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l25_e68f9c066f_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l26_3953cfda15_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l28_fa5f01525c_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_e5cf526b71(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc = False
def fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc, unit_3d0c4d3b503e, unit_73e301235121, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f4861eeacc = True
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l89_8ab40717a2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l90_7eadb0def4_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l91_73f9084c56_8 = _roots.bind(_Cell(None, False))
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
                                    value_12 = local_t2p_l90_7eadb0def4_7.get()
                                    _stmt_stack[-1].append(value_12)
                                    value_13 = _Cell(value_12)
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_13, value_14)
                                    _stmt_stack[-1].append(value_15)
                                    local_t2p_l91_73f9084c56_8.value = value_15
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l92_887e886a3b_15 = _roots.bind(_Cell(value_11.value))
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
                                                                        value_22 = local_t2p_l90_7eadb0def4_7.get()
                                                                        _stmt_stack[-1].append(value_22)
                                                                        value_23 = _Cell(value_22)
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_23)
                                                                except _Thrown as value_21:
                                                                    if value_21.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l93_bae8f70828_24 = _roots.bind(_Cell(value_21.value))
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
                                                            local_t2p_l94_457d2acd90_25 = _roots.bind(_Cell(value_18.value))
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
                                            value_27 = local_t2p_l92_887e886a3b_15.get()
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
                    value_28 = local_t2p_l91_73f9084c56_8.get()
                    _stmt_stack[-1].append(value_28)
                    value_29 = value_28
                local_t2p_l95_83189293b8_29 = value_29
                _roots.scopes[-1].append(local_t2p_l95_83189293b8_29)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    try:
                        local_t2p_l96_15cb31a92e_30 = _roots.bind(_Cell(None, False))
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
                                    value_34 = local_t2p_l90_7eadb0def4_7.get()
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell(value_34)
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_35, value_36)
                                    _stmt_stack[-1].append(value_37)
                                    local_t2p_l96_15cb31a92e_30.value = value_37
                                except (_Return, _Thrown) as _stmt_error:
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
                                        local_t2p_l97_710aa6b62f_37 = _roots.bind(_Cell(value_33.value))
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
                                                                        value_44 = local_t2p_l90_7eadb0def4_7.get()
                                                                        _stmt_stack[-1].append(value_44)
                                                                        value_45 = _Cell(value_44)
                                                                        _stmt_stack[-1].append(value_45)
                                                                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_45)
                                                                except _Thrown as value_43:
                                                                    if value_43.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l98_fb80d8a83a_46 = _roots.bind(_Cell(value_43.value))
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
                                                            local_t2p_l99_92f082e013_47 = _roots.bind(_Cell(value_40.value))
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
                                            value_49 = local_t2p_l97_710aa6b62f_37.get()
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
                    value_50 = local_t2p_l96_15cb31a92e_30.get()
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
                local_t2p_l100_b145b592de_51 = value_51
                _roots.scopes[-1].append(local_t2p_l100_b145b592de_51)
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l90_7eadb0def4_7.get()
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
                        value_57 = local_t2p_l95_83189293b8_29
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        with _roots.heap.scope_context:
                            try:
                                value_59 = local_t2p_l100_b145b592de_51
                                local_t2p_l101_11840e347f_59 = value_59
                                _roots.scopes[-1].append(local_t2p_l101_11840e347f_59)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_61 = local_t2p_l101_11840e347f_59
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = "getState"
                                value_64 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_63,))
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_62, value_65)
                                _stmt_stack[-1].append(value_66)
                                local_t2p_l102_cfdbf1cea5_66 = value_66
                                _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_66)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_68 = local_t2p_l101_11840e347f_59
                                value_69 = _Cell(value_68)
                                _stmt_stack[-1].append(value_69)
                                value_70 = local_t2p_l102_cfdbf1cea5_66
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_69, value_71)
                                _stmt_stack[-1].append(value_72)
                                local_t2p_l103_c6600a5705_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l103_c6600a5705_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_74 = local_t2p_l103_c6600a5705_72
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l101_11840e347f_59
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l102_cfdbf1cea5_66
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            with _roots.heap.scope_context:
                                try:
                                    value_80 = _Vector([], 0)
                                    local_t2p_l104_7e36effbcb_80 = _roots.bind(_Cell(value_80))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_82 = _roots.keep(local_t2p_l104_7e36effbcb_80)
                                value_83 = value_82
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_75, value_77, value_79, value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = value_85
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = _roots.keep(_Vector([value_58, value_87], 2))
                        local_t2p_l105_94afa48e74_88 = _roots.bind(_Cell(value_88))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = _roots.keep(local_t2p_l105_94afa48e74_88)
                    value_91 = value_90
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_92)
                _stmt_stack[-1].append(value_93)
                raise _Return(value_93)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_5e9b620d4f = False
def fn____npm_cache_packages_087394cbb9aede56c3_5e9b620d4f(state, local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, local_t2p_l465_674f3ec0aa_4, local_t2p_l466_b2a921a891_5, local_t2p_l467_77efe3b9a4_6, local_t2p_l468_2160f67ed6_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_5e9b620d4f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_5e9b620d4f, unit_232313f05355, unit_2abf66c5db29, unit_4d89f1d7a209, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_958813c7e5b7, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b37e5fdd30c9, unit_c5fed1039dd5, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_d8d0bbb06088, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_5e9b620d4f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_4 as unit_2abf66c5db29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_f as unit_b37e5fdd30c9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_5e9b620d4f = True
    with state._heap.frame(state, (local_t2p_l461_2459c399db_0, local_t2p_l462_8dbc4a143e_1, local_t2p_l463_04970c883d_2, local_t2p_l464_06b95a23fa_3, local_t2p_l465_674f3ec0aa_4, local_t2p_l466_b2a921a891_5, local_t2p_l467_77efe3b9a4_6, local_t2p_l468_2160f67ed6_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("enabled")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l469_aa49a37ac2_11 = _roots.bind(_Cell(value_11))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("anonymousActionType")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l470_0dc2b312c2_15 = value_15
                _roots.scopes[-1].append(local_t2p_l470_0dc2b312c2_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("store")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l471_c83676c4ec_19 = value_19
                _roots.scopes[-1].append(local_t2p_l471_c83676c4ec_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("options")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l472_0e053d156a_23 = value_23
                _roots.scopes[-1].append(local_t2p_l472_0e053d156a_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = _Cell("extensionConnector")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                local_t2p_l473_c953517ffb_27 = value_27
                _roots.scopes[-1].append(local_t2p_l473_c953517ffb_27)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_29 = _Cell("connection")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(False)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_29, value_30)
                _stmt_stack[-1].append(value_31)
                local_t2p_l474_1c07885d0b_31 = value_31
                _roots.scopes[-1].append(local_t2p_l474_1c07885d0b_31)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_33 = _Cell("connectionInformation")
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(False)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                local_t2p_l475_7e914a0058_35 = _roots.bind(_Cell(value_35))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = _Cell("isRecording")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                local_t2p_l476_ffeb3cef7b_39 = value_39
                _roots.scopes[-1].append(local_t2p_l476_ffeb3cef7b_39)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_41 = _Cell("setStateFromDevtools")
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(False)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                local_t2p_l477_c38470c0d3_43 = value_43
                _roots.scopes[-1].append(local_t2p_l477_c38470c0d3_43)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = _Cell("initialState")
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(False)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_45, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l478_ae37251f97_47 = _roots.bind(_Cell(value_47))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_49 = local_t2p_l462_8dbc4a143e_1.get()
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_50)
                _stmt_stack[-1].append(value_51)
                local_t2p_l479_05409d6a8c_51 = value_51
                _roots.scopes[-1].append(local_t2p_l479_05409d6a8c_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_53 = local_t2p_l469_aa49a37ac2_11.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l479_05409d6a8c_51
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("enabled")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_59)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_61 = local_t2p_l470_0dc2b312c2_15
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = local_t2p_l479_05409d6a8c_51
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell("anonymousActionType")
                _stmt_stack[-1].append(value_65)
                value_66 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_64, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_62, value_67)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_69 = local_t2p_l471_c83676c4ec_19
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l479_05409d6a8c_51
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = _Cell("store")
                _stmt_stack[-1].append(value_73)
                value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_70, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l472_0e053d156a_23
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = local_t2p_l479_05409d6a8c_51
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                with _roots.heap.scope_context:
                    try:
                        value_81 = "store"
                        value_82 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_81,))
                        value_83 = _Cell(value_82)
                        value_84 = "anonymousActionType"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        value_86 = _Cell(value_85)
                        value_87 = "enabled"
                        value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                        value_89 = _Cell(value_88)
                        value_90 = _Vector([value_83, value_86, value_89], 3)
                        local_t2p_l480_3616a0eccc_90 = _roots.bind(_Cell(value_90))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_92 = _roots.keep(local_t2p_l480_3616a0eccc_90)
                    value_93 = value_92
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd(state, value_80, value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_96)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_98 = local_t2p_l473_c953517ffb_27
                value_99 = _Cell(value_98)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_99, value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                value_103 = None
                try:
                    try:
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_105():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_106 = local_t2p_l469_aa49a37ac2_11.get()
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_107)
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = _Cell(value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_109, value_111)
                                                    value_113 = not (value_112)
                                                    value_114 = value_113
                                                    value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_114,))
                                                    _stmt_stack[-1].append(value_115)
                                                    value_116 = _Cell(value_115)
                                                    _stmt_stack[-1].append(value_116)
                                                    value_117 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_116)
                                                    if value_117:
                                                        value_119 = local_t2p_l469_aa49a37ac2_11.get()
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = _Cell(value_119)
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_118 = value_121
                                                    else:
                                                        value_122 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
                                                        _stmt_stack[-1].append(value_122)
                                                        value_123 = _Cell(value_122)
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _Cell("node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs")
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_123, value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        value_126 = _Cell(value_125)
                                                        _stmt_stack[-1].append(value_126)
                                                        value_127 = _Cell("env")
                                                        _stmt_stack[-1].append(value_127)
                                                        value_128 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_126, value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = _Cell(value_128)
                                                        _stmt_stack[-1].append(value_129)
                                                        value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_129)
                                                        if value_130:
                                                            value_132 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
                                                            _stmt_stack[-1].append(value_132)
                                                            value_133 = _Cell(value_132)
                                                            _stmt_stack[-1].append(value_133)
                                                            value_134 = _Cell("node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs")
                                                            _stmt_stack[-1].append(value_134)
                                                            value_135 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_133, value_134)
                                                            _stmt_stack[-1].append(value_135)
                                                            value_136 = _Cell(value_135)
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = _Cell("env")
                                                            _stmt_stack[-1].append(value_137)
                                                            value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = _Cell(value_138)
                                                            _stmt_stack[-1].append(value_139)
                                                            value_140 = _Cell("MODE")
                                                            _stmt_stack[-1].append(value_140)
                                                            value_141 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_139, value_140)
                                                            _stmt_stack[-1].append(value_141)
                                                            value_131 = value_141
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_142 = 0.0
                                                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_142,))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = value_144
                                                            value_131 = value_145
                                                        value_146 = _Cell(value_131)
                                                        _stmt_stack[-1].append(value_146)
                                                        value_147 = "production"
                                                        value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_147,))
                                                        _stmt_stack[-1].append(value_148)
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_146, value_149)
                                                        value_151 = not (value_150)
                                                        value_152 = value_151
                                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_152,))
                                                        _stmt_stack[-1].append(value_153)
                                                        value_118 = value_153
                                                    local_t2p_l481_b96326ab50_153 = value_118
                                                    _roots.scopes[-1].append(local_t2p_l481_b96326ab50_153)
                                                value_155 = local_t2p_l481_b96326ab50_153
                                                value_156 = _Cell(value_155)
                                                _stmt_stack[-1].append(value_156)
                                                value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                                                if value_157:
                                                    value_159 = _Cell("window")
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = _Cell(True)
                                                    _stmt_stack[-1].append(value_160)
                                                    value_161 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_159, value_160)
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = _Cell(value_161)
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = _Cell("__REDUX_DEVTOOLS_EXTENSION__")
                                                    _stmt_stack[-1].append(value_163)
                                                    value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                                                    _stmt_stack[-1].append(value_164)
                                                    value_158 = value_164
                                                else:
                                                    value_165 = local_t2p_l481_b96326ab50_153
                                                    value_158 = value_165
                                                value_166 = _roots.keep(value_158)
                                            return value_166
                                        value_167 = _roots.keep(value_105())
                                        local_t2p_l482_951451dd01_167 = value_167
                                        _roots.scopes[-1].append(local_t2p_l482_951451dd01_167)
                                    _stmt_stack.append([])
                                    try:
                                        value_169 = local_t2p_l473_c953517ffb_27
                                        value_170 = _Cell(value_169)
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = local_t2p_l482_951451dd01_167
                                        value_172 = _Cell(value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_170, value_172)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_174 = local_t2p_l482_951451dd01_167
                                    value_175 = value_174
                                value_176 = _roots.keep(value_175)
                    except _Thrown as value_104:
                        if value_104.type_key == "_exception_e18b50ad06c684":
                            with _roots.heap.scope_context:
                                local_t2p_l483_22f2ebc3d5_176 = _roots.bind(_Cell(value_104.value))
                        else:
                            raise
                except BaseException as value_104:
                    value_103 = value_104
                if not isinstance(value_103, (_Exit, _Abort)):
                    try:
                        with _Unwinding(state, value_103):
                            pass
                    except BaseException as value_104:
                        value_103 = value_104
                if value_103 is not None:
                    raise value_103
            _stmt_stack.append([])
            try:
                value_178 = local_t2p_l473_c953517ffb_27
                value_179 = _Cell(value_178)
                _stmt_stack[-1].append(value_179)
                value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                _stmt_stack[-1].append(value_180)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_181)
                value_183 = not (value_182)
                value_184 = value_183
                value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_184,))
                _stmt_stack[-1].append(value_185)
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                value_187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_186)
                if value_187:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_188 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
                                _stmt_stack[-1].append(value_188)
                                value_189 = _Cell(value_188)
                                _stmt_stack[-1].append(value_189)
                                value_190 = _Cell("node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs")
                                _stmt_stack[-1].append(value_190)
                                value_191 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_189, value_190)
                                _stmt_stack[-1].append(value_191)
                                value_192 = _Cell(value_191)
                                _stmt_stack[-1].append(value_192)
                                value_193 = _Cell("env")
                                _stmt_stack[-1].append(value_193)
                                value_194 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_192, value_193)
                                _stmt_stack[-1].append(value_194)
                                value_195 = _Cell(value_194)
                                _stmt_stack[-1].append(value_195)
                                value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_195)
                                if value_196:
                                    value_198 = state.global____npm_cache_packages_087394cbb9aede56c3_c68188dd14.get()
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = _Cell("node_modules/.tag-locked/1a4063f2bcc442eed4a593a28845033f96d03df0a742a2207713a83a8976dc09/esm/middleware.mjs")
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = unit_d8d0bbb06088.fn_t2p_rt_node_module_location_ts_jsNodeDep_ffa42ab824(state, value_199, value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = _Cell(value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell("env")
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_202, value_203)
                                    _stmt_stack[-1].append(value_204)
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell("MODE")
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_205, value_206)
                                    _stmt_stack[-1].append(value_207)
                                    value_197 = value_207
                                else:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_208 = 0.0
                                            value_209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_208,))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_210)
                                        value_211 = value_210
                                    value_197 = value_211
                                value_212 = _Cell(value_197)
                                _stmt_stack[-1].append(value_212)
                                value_213 = "production"
                                value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                                _stmt_stack[-1].append(value_214)
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_212, value_215)
                                value_217 = not (value_216)
                                value_218 = value_217
                                value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_218,))
                                _stmt_stack[-1].append(value_219)
                                local_t2p_l484_6f79ce13b2_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l484_6f79ce13b2_219)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_221 = local_t2p_l484_6f79ce13b2_219
                            value_222 = _Cell(value_221)
                            _stmt_stack[-1].append(value_222)
                            value_223 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_222)
                            if value_223:
                                value_225 = local_t2p_l469_aa49a37ac2_11.get()
                                _stmt_stack[-1].append(value_225)
                                value_226 = _Cell(value_225)
                                _stmt_stack[-1].append(value_226)
                                value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                                _stmt_stack[-1].append(value_227)
                                value_224 = value_227
                            else:
                                value_228 = local_t2p_l484_6f79ce13b2_219
                                value_224 = value_228
                            value_229 = _roots.keep(value_224)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_230)
                        if value_231:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_232 = _Cell("console")
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = _Cell(True)
                                        _stmt_stack[-1].append(value_233)
                                        value_234 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_232, value_233)
                                        _stmt_stack[-1].append(value_234)
                                        local_t2p_l485_5c45851d91_234 = value_234
                                        _roots.scopes[-1].append(local_t2p_l485_5c45851d91_234)
                                    with _roots.heap.statement_context:
                                        value_236 = local_t2p_l485_5c45851d91_234
                                        value_237 = _Cell(value_236)
                                        _stmt_stack[-1].append(value_237)
                                        value_238 = "warn"
                                        value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_238,))
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = _Cell(value_239)
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_237, value_240)
                                        _stmt_stack[-1].append(value_241)
                                        local_t2p_l486_cac44bebe9_241 = value_241
                                        _roots.scopes[-1].append(local_t2p_l486_cac44bebe9_241)
                                    with _roots.heap.statement_context:
                                        value_243 = local_t2p_l485_5c45851d91_234
                                        value_244 = _Cell(value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = local_t2p_l486_cac44bebe9_241
                                        value_246 = _Cell(value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_244, value_246)
                                        _stmt_stack[-1].append(value_247)
                                        local_t2p_l487_b0a398fc1c_247 = value_247
                                        _roots.scopes[-1].append(local_t2p_l487_b0a398fc1c_247)
                                    value_249 = local_t2p_l487_b0a398fc1c_247
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = local_t2p_l485_5c45851d91_234
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = local_t2p_l486_cac44bebe9_241
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_255 = "[zustand devtools middleware] Please install/enable Redux devtools extension"
                                            value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                                            value_257 = _Cell(value_256)
                                            value_258 = _Vector([value_257], 1)
                                            local_t2p_l488_78b76163f2_258 = _roots.bind(_Cell(value_258))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_260 = _roots.keep(local_t2p_l488_78b76163f2_258)
                                        value_261 = value_260
                                    value_262 = _Cell(value_261)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_250, value_252, value_254, value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = value_263
                            except (_Return, _Thrown) as _stmt_error:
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
                        value_265 = local_t2p_l461_2459c399db_0.get()
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell(value_265)
                        _stmt_stack[-1].append(value_266)
                        value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        with _roots.heap.scope_context:
                            try:
                                value_269 = local_t2p_l466_b2a921a891_5.get()
                                value_270 = _Cell(value_269)
                                value_271 = local_t2p_l467_77efe3b9a4_6.get()
                                value_272 = _Cell(value_271)
                                value_273 = local_t2p_l468_2160f67ed6_7.get()
                                value_274 = _Cell(value_273)
                                value_275 = _Vector([value_270, value_272, value_274], 3)
                                local_t2p_l489_42336b02b8_275 = _roots.bind(_Cell(value_275))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_277 = _roots.keep(local_t2p_l489_42336b02b8_275)
                            value_278 = value_277
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell("fn")
                        _stmt_stack[-1].append(value_280)
                        value_281 = _Cell(True)
                        _stmt_stack[-1].append(value_281)
                        value_282 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_266, value_268, value_279, value_280, value_281)
                        _stmt_stack[-1].append(value_282)
                        raise _Return(value_282)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_283 = state.global____npm_cache_packages_087394cbb9aede56c3_391f4e7c4c.get()
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell("extractConnectionInformation")
                _stmt_stack[-1].append(value_285)
                value_286 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_284, value_285)
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_290 = local_t2p_l471_c83676c4ec_19
                        value_291 = _Cell(value_290)
                        _stmt_stack[-1].append(value_291)
                        value_292 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = local_t2p_l473_c953517ffb_27
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell(value_296)
                        _stmt_stack[-1].append(value_297)
                        value_298 = local_t2p_l472_0e053d156a_23
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = _roots.keep(_Vector([value_293, value_297, value_301], 3))
                        local_t2p_l490_58e23165ad_302 = _roots.bind(_Cell(value_302))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_304 = _roots.keep(local_t2p_l490_58e23165ad_302)
                    value_305 = value_304
                value_306 = _Cell(value_305)
                _stmt_stack[-1].append(value_306)
                value_307 = _Cell("extractConnectionInformation")
                _stmt_stack[-1].append(value_307)
                value_308 = _Cell(True)
                _stmt_stack[-1].append(value_308)
                value_309 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_287, value_289, value_306, value_307, value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = _Cell(value_309)
                _stmt_stack[-1].append(value_310)
                value_311 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsDestructurable_396415___b71040f2c2(state, value_310)
                _stmt_stack[-1].append(value_311)
                local_t2p_l491_126243e8fb_311 = value_311
                _roots.scopes[-1].append(local_t2p_l491_126243e8fb_311)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_313 = local_t2p_l474_1c07885d0b_31
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = local_t2p_l491_126243e8fb_311
                value_316 = _Cell(value_315)
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell("connection")
                _stmt_stack[-1].append(value_317)
                value_318 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_316, value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = _Cell(value_318)
                _stmt_stack[-1].append(value_319)
                value_320 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_314, value_319)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_321 = local_t2p_l475_7e914a0058_35.get()
                _stmt_stack[-1].append(value_321)
                value_322 = _Cell(value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = local_t2p_l491_126243e8fb_311
                value_324 = _Cell(value_323)
                _stmt_stack[-1].append(value_324)
                with _roots.heap.scope_context:
                    try:
                        value_325 = "connection"
                        value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
                        value_327 = _Cell(value_326)
                        value_328 = _Vector([value_327], 1)
                        local_t2p_l492_e3178678e3_328 = _roots.bind(_Cell(value_328))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_330 = _roots.keep(local_t2p_l492_e3178678e3_328)
                    value_331 = value_330
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsObjectRest_400141____ebbac056bd(state, value_324, value_332)
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(value_333)
                _stmt_stack[-1].append(value_334)
                value_335 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_322, value_334)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_336 = local_t2p_l476_ffeb3cef7b_39
                value_337 = _Cell(value_336)
                _stmt_stack[-1].append(value_337)
                value_338 = True
                value_339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_338,))
                _stmt_stack[-1].append(value_339)
                value_340 = _Cell(value_339)
                _stmt_stack[-1].append(value_340)
                value_341 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_337, value_340)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_342 = local_t2p_l468_2160f67ed6_7.get()
                        local_t2p_l493_fa8f39ed4f_342 = value_342
                        _roots.scopes[-1].append(local_t2p_l493_fa8f39ed4f_342)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_344 = "setState"
                        value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_344,))
                        local_t2p_l494_ab787e6efb_345 = value_345
                        _roots.scopes[-1].append(local_t2p_l494_ab787e6efb_345)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_347 = _Cell("")
                            _stmt_stack[-1].append(value_347)
                            value_348 = _Cell(3.0)
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell("")
                            _stmt_stack[-1].append(value_349)
                            value_350 = _Cell(False)
                            _stmt_stack[-1].append(value_350)
                            value_351 = _Cell(True)
                            _stmt_stack[-1].append(value_351)
                            value_352 = local_t2p_l466_b2a921a891_5.get()
                            _stmt_stack[-1].append(value_352)
                            value_353 = _Cell(value_352)
                            _stmt_stack[-1].append(value_353)
                            value_354 = local_t2p_l467_77efe3b9a4_6.get()
                            _stmt_stack[-1].append(value_354)
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = local_t2p_l468_2160f67ed6_7.get()
                            _stmt_stack[-1].append(value_356)
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = local_t2p_l470_0dc2b312c2_15
                            value_359 = _Cell(value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = local_t2p_l471_c83676c4ec_19
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = local_t2p_l472_0e053d156a_23
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = local_t2p_l474_1c07885d0b_31
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = local_t2p_l476_ffeb3cef7b_39
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            def value_368(capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7):
                                def invoke(argument8, argument9, argument10, argument11):
                                    return unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7, _Cell(argument8), _Cell(argument9), _Cell(argument10), _Cell(argument11))
                                def clone():
                                    value_369 = capture0.get()
                                    value_370 = _storage._copy_e18b50ad06c684(value_369, True)
                                    value_371 = _Cell(value_370)
                                    value_372 = capture1.get()
                                    value_373 = _storage._copy_e18b50ad06c684(value_372, True)
                                    value_374 = _Cell(value_373)
                                    value_375 = capture2.get()
                                    value_376 = _storage._copy_e18b50ad06c684(value_375, True)
                                    value_377 = _Cell(value_376)
                                    value_378 = capture3.get()
                                    value_379 = _Cell(value_378)
                                    value_380 = capture4.get()
                                    value_381 = _Cell(value_380)
                                    value_382 = capture5.get()
                                    value_383 = _Cell(value_382)
                                    value_384 = capture6.get()
                                    value_385 = _Cell(value_384)
                                    value_386 = capture7.get()
                                    value_387 = _Cell(value_386)
                                    return value_368(value_371, value_374, value_377, value_379, value_381, value_383, value_385, value_387)
                                return _Function(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b, invoke, clone, state._function_code(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_bbc6445e0b), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, capture7,))
                            value_388 = _roots.keep(value_368(value_353, value_355, value_357, value_359, value_361, value_363, value_365, value_367))
                            value_389 = _Cell(value_388)
                            _stmt_stack[-1].append(value_389)
                            value_390 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_347, value_348, value_349, value_350, value_351, value_389)
                            _stmt_stack[-1].append(value_390)
                            local_t2p_l495_67f356c5ec_390 = value_390
                            _roots.scopes[-1].append(local_t2p_l495_67f356c5ec_390)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_392 = local_t2p_l493_fa8f39ed4f_342
                            value_393 = _Cell(value_392)
                            _stmt_stack[-1].append(value_393)
                            value_394 = local_t2p_l494_ab787e6efb_345
                            value_395 = _Cell(value_394)
                            _stmt_stack[-1].append(value_395)
                            value_396 = local_t2p_l495_67f356c5ec_390
                            value_397 = _Cell(value_396)
                            _stmt_stack[-1].append(value_397)
                            value_398 = _Cell(True)
                            _stmt_stack[-1].append(value_398)
                            value_399 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_393, value_395, value_397, value_398)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_400 = local_t2p_l495_67f356c5ec_390
                        value_401 = value_400
                    value_402 = _roots.keep(value_401)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_403 = local_t2p_l477_c38470c0d3_43
                value_404 = _Cell(value_403)
                _stmt_stack[-1].append(value_404)
                value_405 = _Cell("setStateFromDevtools")
                _stmt_stack[-1].append(value_405)
                value_406 = _Cell(0.0)
                _stmt_stack[-1].append(value_406)
                value_407 = _Cell("")
                _stmt_stack[-1].append(value_407)
                value_408 = _Cell(False)
                _stmt_stack[-1].append(value_408)
                value_409 = _Cell(True)
                _stmt_stack[-1].append(value_409)
                value_410 = local_t2p_l466_b2a921a891_5.get()
                _stmt_stack[-1].append(value_410)
                value_411 = _Cell(value_410)
                _stmt_stack[-1].append(value_411)
                value_412 = local_t2p_l476_ffeb3cef7b_39
                value_413 = _Cell(value_412)
                _stmt_stack[-1].append(value_413)
                def value_414(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_415 = capture0.get()
                        value_416 = _storage._copy_e18b50ad06c684(value_415, True)
                        value_417 = _Cell(value_416)
                        value_418 = capture1.get()
                        value_419 = _Cell(value_418)
                        return value_414(value_417, value_419)
                    return _Function(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa, invoke, clone, state._function_code(unit_b37e5fdd30c9.fn____npm_cache_packages_087394cbb9aede56c3_5a073bfbaa), (state, capture0, capture1,))
                value_420 = _roots.keep(value_414(value_411, value_413))
                value_421 = _Cell(value_420)
                _stmt_stack[-1].append(value_421)
                value_422 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_405, value_406, value_407, value_408, value_409, value_421)
                _stmt_stack[-1].append(value_422)
                value_423 = _Cell(value_422)
                _stmt_stack[-1].append(value_423)
                value_424 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_404, value_423)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_425 = local_t2p_l478_ae37251f97_47.get()
                _stmt_stack[-1].append(value_425)
                value_426 = _Cell(value_425)
                _stmt_stack[-1].append(value_426)
                value_427 = local_t2p_l461_2459c399db_0.get()
                _stmt_stack[-1].append(value_427)
                value_428 = _Cell(value_427)
                _stmt_stack[-1].append(value_428)
                value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_429)
                value_430 = _Cell(value_429)
                _stmt_stack[-1].append(value_430)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_431 = local_t2p_l468_2160f67ed6_7.get()
                        _stmt_stack[-1].append(value_431)
                        value_432 = _Cell(value_431)
                        _stmt_stack[-1].append(value_432)
                        value_433 = _Cell("setState")
                        _stmt_stack[-1].append(value_433)
                        value_434 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_432, value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = _Cell(value_434)
                        _stmt_stack[-1].append(value_435)
                        value_436 = local_t2p_l467_77efe3b9a4_6.get()
                        _stmt_stack[-1].append(value_436)
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = local_t2p_l468_2160f67ed6_7.get()
                        _stmt_stack[-1].append(value_438)
                        value_439 = _Cell(value_438)
                        _stmt_stack[-1].append(value_439)
                        value_440 = _roots.keep(_Vector([value_435, value_437, value_439], 3))
                        local_t2p_l496_5b2a6fdfe1_440 = _roots.bind(_Cell(value_440))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_442 = _roots.keep(local_t2p_l496_5b2a6fdfe1_440)
                    value_443 = value_442
                value_444 = _Cell(value_443)
                _stmt_stack[-1].append(value_444)
                value_445 = _Cell("fn")
                _stmt_stack[-1].append(value_445)
                value_446 = _Cell(True)
                _stmt_stack[-1].append(value_446)
                value_447 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_428, value_430, value_444, value_445, value_446)
                _stmt_stack[-1].append(value_447)
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_426, value_448)
            except (_Return, _Thrown) as _stmt_error:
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
                value_450 = local_t2p_l475_7e914a0058_35.get()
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
                value_457 = "untracked"
                value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
                _stmt_stack[-1].append(value_458)
                value_459 = _Cell(value_458)
                _stmt_stack[-1].append(value_459)
                value_460 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_456, value_459)
                value_461 = value_460
                value_462 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_461,))
                _stmt_stack[-1].append(value_462)
                value_463 = _Cell(value_462)
                _stmt_stack[-1].append(value_463)
                value_464 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_463)
                if value_464:
                    _stmt_stack.append([])
                    try:
                        value_465 = local_t2p_l474_1c07885d0b_31
                        value_466 = _Cell(value_465)
                        _stmt_stack[-1].append(value_466)
                        value_467 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_466)
                        _stmt_stack[-1].append(value_467)
                        value_468 = _Cell(value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_469)
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_468, value_470)
                        value_472 = value_471
                        value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_472,))
                        _stmt_stack[-1].append(value_473)
                        value_474 = _Cell(value_473)
                        _stmt_stack[-1].append(value_474)
                        value_475 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_474)
                        if value_475:
                            with _roots.heap.scope_context:
                                try:
                                    value_477 = 0.0
                                    value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_477,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_479)
                                value_480 = value_479
                            value_476 = value_480
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_481 = local_t2p_l474_1c07885d0b_31
                                    value_482 = _Cell(value_481)
                                    _stmt_stack[-1].append(value_482)
                                    value_483 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_482)
                                    _stmt_stack[-1].append(value_483)
                                    local_t2p_l497_ae6655a79d_483 = value_483
                                    _roots.scopes[-1].append(local_t2p_l497_ae6655a79d_483)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_485 = local_t2p_l497_ae6655a79d_483
                                    value_486 = _Cell(value_485)
                                    _stmt_stack[-1].append(value_486)
                                    value_487 = "init"
                                    value_488 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_487,))
                                    _stmt_stack[-1].append(value_488)
                                    value_489 = _Cell(value_488)
                                    _stmt_stack[-1].append(value_489)
                                    value_490 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_486, value_489)
                                    _stmt_stack[-1].append(value_490)
                                    local_t2p_l498_469f77a78e_490 = value_490
                                    _roots.scopes[-1].append(local_t2p_l498_469f77a78e_490)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_492 = local_t2p_l497_ae6655a79d_483
                                    value_493 = _Cell(value_492)
                                    _stmt_stack[-1].append(value_493)
                                    value_494 = local_t2p_l498_469f77a78e_490
                                    value_495 = _Cell(value_494)
                                    _stmt_stack[-1].append(value_495)
                                    value_496 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_493, value_495)
                                    _stmt_stack[-1].append(value_496)
                                    local_t2p_l499_e1383f4d52_496 = value_496
                                    _roots.scopes[-1].append(local_t2p_l499_e1383f4d52_496)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_498 = local_t2p_l499_e1383f4d52_496
                                value_499 = _Cell(value_498)
                                _stmt_stack[-1].append(value_499)
                                value_500 = local_t2p_l497_ae6655a79d_483
                                value_501 = _Cell(value_500)
                                _stmt_stack[-1].append(value_501)
                                value_502 = local_t2p_l498_469f77a78e_490
                                value_503 = _Cell(value_502)
                                _stmt_stack[-1].append(value_503)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_504 = local_t2p_l478_ae37251f97_47.get()
                                        _stmt_stack[-1].append(value_504)
                                        value_505 = _Cell(value_504)
                                        _stmt_stack[-1].append(value_505)
                                        value_506 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_505)
                                        _stmt_stack[-1].append(value_506)
                                        value_507 = _Cell(value_506)
                                        _stmt_stack[-1].append(value_507)
                                        value_508 = _roots.keep(_Vector([value_507], 1))
                                        local_t2p_l500_93817ce5d7_508 = _roots.bind(_Cell(value_508))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_510 = _roots.keep(local_t2p_l500_93817ce5d7_508)
                                    value_511 = value_510
                                value_512 = _Cell(value_511)
                                _stmt_stack[-1].append(value_512)
                                value_513 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_499, value_501, value_503, value_512)
                                _stmt_stack[-1].append(value_513)
                                value_514 = value_513
                            value_476 = value_514
                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_515 = local_t2p_l475_7e914a0058_35.get()
                                _stmt_stack[-1].append(value_515)
                                value_516 = _Cell(value_515)
                                _stmt_stack[-1].append(value_516)
                                value_517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_516)
                                _stmt_stack[-1].append(value_517)
                                value_518 = _Cell(value_517)
                                _stmt_stack[-1].append(value_518)
                                value_519 = _Cell("stores")
                                _stmt_stack[-1].append(value_519)
                                value_520 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_518, value_519)
                                _stmt_stack[-1].append(value_520)
                                local_t2p_l501_1fb8749e80_520 = value_520
                                _roots.scopes[-1].append(local_t2p_l501_1fb8749e80_520)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_522 = local_t2p_l475_7e914a0058_35.get()
                                _stmt_stack[-1].append(value_522)
                                value_523 = _Cell(value_522)
                                _stmt_stack[-1].append(value_523)
                                value_524 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_523)
                                _stmt_stack[-1].append(value_524)
                                value_525 = _Cell(value_524)
                                _stmt_stack[-1].append(value_525)
                                value_526 = _Cell("store")
                                _stmt_stack[-1].append(value_526)
                                value_527 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_525, value_526)
                                _stmt_stack[-1].append(value_527)
                                local_t2p_l502_99e128b1e4_527 = value_527
                                _roots.scopes[-1].append(local_t2p_l502_99e128b1e4_527)
                            except (_Return, _Thrown) as _stmt_error:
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
                                    value_529 = local_t2p_l468_2160f67ed6_7.get()
                                    local_t2p_l503_ed16e6bea3_529 = value_529
                                    _roots.scopes[-1].append(local_t2p_l503_ed16e6bea3_529)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_531 = local_t2p_l501_1fb8749e80_520
                                    value_532 = _Cell(value_531)
                                    _stmt_stack[-1].append(value_532)
                                    value_533 = local_t2p_l502_99e128b1e4_527
                                    value_534 = _Cell(value_533)
                                    _stmt_stack[-1].append(value_534)
                                    value_535 = local_t2p_l503_ed16e6bea3_529
                                    value_536 = _Cell(value_535)
                                    _stmt_stack[-1].append(value_536)
                                    value_537 = _Cell(True)
                                    _stmt_stack[-1].append(value_537)
                                    value_538 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_532, value_534, value_536, value_537)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_539 = local_t2p_l503_ed16e6bea3_529
                                value_540 = value_539
                            value_541 = _roots.keep(value_540)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_542 = local_t2p_l474_1c07885d0b_31
                        value_543 = _Cell(value_542)
                        _stmt_stack[-1].append(value_543)
                        value_544 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_543)
                        _stmt_stack[-1].append(value_544)
                        value_545 = _Cell(value_544)
                        _stmt_stack[-1].append(value_545)
                        value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_546)
                        value_547 = _Cell(value_546)
                        _stmt_stack[-1].append(value_547)
                        value_548 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_545, value_547)
                        value_549 = value_548
                        value_550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_549,))
                        _stmt_stack[-1].append(value_550)
                        value_551 = _Cell(value_550)
                        _stmt_stack[-1].append(value_551)
                        value_552 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_551)
                        if value_552:
                            with _roots.heap.scope_context:
                                try:
                                    value_554 = 0.0
                                    value_555 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_554,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_556)
                                value_557 = value_556
                            value_553 = value_557
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_558 = local_t2p_l474_1c07885d0b_31
                                    value_559 = _Cell(value_558)
                                    _stmt_stack[-1].append(value_559)
                                    value_560 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_559)
                                    _stmt_stack[-1].append(value_560)
                                    local_t2p_l504_6040cb87d3_560 = value_560
                                    _roots.scopes[-1].append(local_t2p_l504_6040cb87d3_560)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_562 = local_t2p_l504_6040cb87d3_560
                                    value_563 = _Cell(value_562)
                                    _stmt_stack[-1].append(value_563)
                                    value_564 = "init"
                                    value_565 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_564,))
                                    _stmt_stack[-1].append(value_565)
                                    value_566 = _Cell(value_565)
                                    _stmt_stack[-1].append(value_566)
                                    value_567 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_563, value_566)
                                    _stmt_stack[-1].append(value_567)
                                    local_t2p_l505_c54c4e8bce_567 = value_567
                                    _roots.scopes[-1].append(local_t2p_l505_c54c4e8bce_567)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_569 = local_t2p_l504_6040cb87d3_560
                                    value_570 = _Cell(value_569)
                                    _stmt_stack[-1].append(value_570)
                                    value_571 = local_t2p_l505_c54c4e8bce_567
                                    value_572 = _Cell(value_571)
                                    _stmt_stack[-1].append(value_572)
                                    value_573 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_570, value_572)
                                    _stmt_stack[-1].append(value_573)
                                    local_t2p_l506_edb8dfdf9f_573 = value_573
                                    _roots.scopes[-1].append(local_t2p_l506_edb8dfdf9f_573)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_575 = local_t2p_l506_edb8dfdf9f_573
                                value_576 = _Cell(value_575)
                                _stmt_stack[-1].append(value_576)
                                value_577 = local_t2p_l504_6040cb87d3_560
                                value_578 = _Cell(value_577)
                                _stmt_stack[-1].append(value_578)
                                value_579 = local_t2p_l505_c54c4e8bce_567
                                value_580 = _Cell(value_579)
                                _stmt_stack[-1].append(value_580)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_581():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_582 = _Cell("Object")
                                                    _stmt_stack[-1].append(value_582)
                                                    value_583 = _Cell(True)
                                                    _stmt_stack[-1].append(value_583)
                                                    value_584 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_582, value_583)
                                                    _stmt_stack[-1].append(value_584)
                                                    local_t2p_l507_974132fc1e_584 = value_584
                                                    _roots.scopes[-1].append(local_t2p_l507_974132fc1e_584)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_586 = local_t2p_l507_974132fc1e_584
                                                    value_587 = _Cell(value_586)
                                                    _stmt_stack[-1].append(value_587)
                                                    value_588 = "fromEntries"
                                                    value_589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_588,))
                                                    _stmt_stack[-1].append(value_589)
                                                    value_590 = _Cell(value_589)
                                                    _stmt_stack[-1].append(value_590)
                                                    value_591 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_587, value_590)
                                                    _stmt_stack[-1].append(value_591)
                                                    local_t2p_l508_c00033ee7a_591 = value_591
                                                    _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_591)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_593 = local_t2p_l507_974132fc1e_584
                                                    value_594 = _Cell(value_593)
                                                    _stmt_stack[-1].append(value_594)
                                                    value_595 = local_t2p_l508_c00033ee7a_591
                                                    value_596 = _Cell(value_595)
                                                    _stmt_stack[-1].append(value_596)
                                                    value_597 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_594, value_596)
                                                    _stmt_stack[-1].append(value_597)
                                                    local_t2p_l509_30ff9f5cf5_597 = value_597
                                                    _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_597)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_599 = local_t2p_l509_30ff9f5cf5_597
                                                value_600 = _Cell(value_599)
                                                _stmt_stack[-1].append(value_600)
                                                value_601 = local_t2p_l507_974132fc1e_584
                                                value_602 = _Cell(value_601)
                                                _stmt_stack[-1].append(value_602)
                                                value_603 = local_t2p_l508_c00033ee7a_591
                                                value_604 = _Cell(value_603)
                                                _stmt_stack[-1].append(value_604)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_605 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_605)
                                                                        value_606 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_606)
                                                                        value_607 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_605, value_606)
                                                                        _stmt_stack[-1].append(value_607)
                                                                        local_t2p_l510_f728cb540b_607 = value_607
                                                                        _roots.scopes[-1].append(local_t2p_l510_f728cb540b_607)
                                                                    with _roots.heap.statement_context:
                                                                        value_609 = local_t2p_l510_f728cb540b_607
                                                                        value_610 = _Cell(value_609)
                                                                        _stmt_stack[-1].append(value_610)
                                                                        value_611 = "entries"
                                                                        value_612 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_611,))
                                                                        _stmt_stack[-1].append(value_612)
                                                                        value_613 = _Cell(value_612)
                                                                        _stmt_stack[-1].append(value_613)
                                                                        value_614 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_610, value_613)
                                                                        _stmt_stack[-1].append(value_614)
                                                                        local_t2p_l511_fda375da5f_614 = value_614
                                                                        _roots.scopes[-1].append(local_t2p_l511_fda375da5f_614)
                                                                    with _roots.heap.statement_context:
                                                                        value_616 = local_t2p_l510_f728cb540b_607
                                                                        value_617 = _Cell(value_616)
                                                                        _stmt_stack[-1].append(value_617)
                                                                        value_618 = local_t2p_l511_fda375da5f_614
                                                                        value_619 = _Cell(value_618)
                                                                        _stmt_stack[-1].append(value_619)
                                                                        value_620 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_617, value_619)
                                                                        _stmt_stack[-1].append(value_620)
                                                                        local_t2p_l512_06d1e42187_620 = value_620
                                                                        _roots.scopes[-1].append(local_t2p_l512_06d1e42187_620)
                                                                    value_622 = local_t2p_l512_06d1e42187_620
                                                                    value_623 = _Cell(value_622)
                                                                    _stmt_stack[-1].append(value_623)
                                                                    value_624 = local_t2p_l510_f728cb540b_607
                                                                    value_625 = _Cell(value_624)
                                                                    _stmt_stack[-1].append(value_625)
                                                                    value_626 = local_t2p_l511_fda375da5f_614
                                                                    value_627 = _Cell(value_626)
                                                                    _stmt_stack[-1].append(value_627)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_628 = local_t2p_l475_7e914a0058_35.get()
                                                                            _stmt_stack[-1].append(value_628)
                                                                            value_629 = _Cell(value_628)
                                                                            _stmt_stack[-1].append(value_629)
                                                                            value_630 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_629)
                                                                            _stmt_stack[-1].append(value_630)
                                                                            value_631 = _Cell(value_630)
                                                                            _stmt_stack[-1].append(value_631)
                                                                            value_632 = _Cell("stores")
                                                                            _stmt_stack[-1].append(value_632)
                                                                            value_633 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_631, value_632)
                                                                            _stmt_stack[-1].append(value_633)
                                                                            value_634 = _Cell(value_633)
                                                                            _stmt_stack[-1].append(value_634)
                                                                            value_635 = _roots.keep(_Vector([value_634], 1))
                                                                            local_t2p_l513_e75f8ec5d5_635 = _roots.bind(_Cell(value_635))
                                                                        value_637 = _roots.keep(local_t2p_l513_e75f8ec5d5_635)
                                                                        value_638 = value_637
                                                                    value_639 = _Cell(value_638)
                                                                    _stmt_stack[-1].append(value_639)
                                                                    value_640 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_623, value_625, value_627, value_639)
                                                                    _stmt_stack[-1].append(value_640)
                                                                    value_641 = value_640
                                                                local_t2p_l514_a1b60fd3d9_641 = value_641
                                                                _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_641)
                                                            with _roots.heap.statement_context:
                                                                value_643 = local_t2p_l514_a1b60fd3d9_641
                                                                value_644 = _Cell(value_643)
                                                                _stmt_stack[-1].append(value_644)
                                                                value_645 = "map"
                                                                value_646 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_645,))
                                                                _stmt_stack[-1].append(value_646)
                                                                value_647 = _Cell(value_646)
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_644, value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                local_t2p_l515_5a7553e71f_648 = value_648
                                                                _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_648)
                                                            with _roots.heap.statement_context:
                                                                value_650 = local_t2p_l514_a1b60fd3d9_641
                                                                value_651 = _Cell(value_650)
                                                                _stmt_stack[-1].append(value_651)
                                                                value_652 = local_t2p_l515_5a7553e71f_648
                                                                value_653 = _Cell(value_652)
                                                                _stmt_stack[-1].append(value_653)
                                                                value_654 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_651, value_653)
                                                                _stmt_stack[-1].append(value_654)
                                                                local_t2p_l516_ae30b01bc5_654 = value_654
                                                                _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_654)
                                                            value_656 = local_t2p_l516_ae30b01bc5_654
                                                            value_657 = _Cell(value_656)
                                                            _stmt_stack[-1].append(value_657)
                                                            value_658 = local_t2p_l514_a1b60fd3d9_641
                                                            value_659 = _Cell(value_658)
                                                            _stmt_stack[-1].append(value_659)
                                                            value_660 = local_t2p_l515_5a7553e71f_648
                                                            value_661 = _Cell(value_660)
                                                            _stmt_stack[-1].append(value_661)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_662 = _Cell("")
                                                                    _stmt_stack[-1].append(value_662)
                                                                    value_663 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_663)
                                                                    value_664 = _Cell("")
                                                                    _stmt_stack[-1].append(value_664)
                                                                    value_665 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_665)
                                                                    value_666 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_666)
                                                                    value_667 = local_t2p_l475_7e914a0058_35.get()
                                                                    _stmt_stack[-1].append(value_667)
                                                                    value_668 = _Cell(value_667)
                                                                    _stmt_stack[-1].append(value_668)
                                                                    value_669 = local_t2p_l478_ae37251f97_47.get()
                                                                    _stmt_stack[-1].append(value_669)
                                                                    value_670 = _Cell(value_669)
                                                                    _stmt_stack[-1].append(value_670)
                                                                    def value_671(capture0, capture1):
                                                                        def invoke(argument2, argument3, argument4, argument5):
                                                                            return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_3bbccee696(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                        def clone():
                                                                            value_672 = capture0.get()
                                                                            value_673 = _Cell(value_672)
                                                                            value_674 = capture1.get()
                                                                            value_675 = _Cell(value_674)
                                                                            return value_671(value_673, value_675)
                                                                        return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_3bbccee696, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_3bbccee696), (state, capture0, capture1,))
                                                                    value_676 = _roots.keep(value_671(value_668, value_670))
                                                                    value_677 = _Cell(value_676)
                                                                    _stmt_stack[-1].append(value_677)
                                                                    value_678 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_662, value_663, value_664, value_665, value_666, value_677)
                                                                    _stmt_stack[-1].append(value_678)
                                                                    value_679 = _Cell(value_678)
                                                                    _stmt_stack[-1].append(value_679)
                                                                    value_680 = _roots.keep(_Vector([value_679], 1))
                                                                    local_t2p_l517_0d317d136f_680 = _roots.bind(_Cell(value_680))
                                                                value_682 = _roots.keep(local_t2p_l517_0d317d136f_680)
                                                                value_683 = value_682
                                                            value_684 = _Cell(value_683)
                                                            _stmt_stack[-1].append(value_684)
                                                            value_685 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_657, value_659, value_661, value_684)
                                                            _stmt_stack[-1].append(value_685)
                                                            value_686 = value_685
                                                        value_687 = _Cell(value_686)
                                                        _stmt_stack[-1].append(value_687)
                                                        value_688 = _roots.keep(_Vector([value_687], 1))
                                                        local_t2p_l518_0660c091ee_688 = _roots.bind(_Cell(value_688))
                                                    value_690 = _roots.keep(local_t2p_l518_0660c091ee_688)
                                                    value_691 = value_690
                                                value_692 = _Cell(value_691)
                                                _stmt_stack[-1].append(value_692)
                                                value_693 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_600, value_602, value_604, value_692)
                                                _stmt_stack[-1].append(value_693)
                                                value_694 = value_693
                                            return value_694
                                        value_695 = _roots.keep(value_581())
                                        value_696 = _Cell(value_695)
                                        _stmt_stack[-1].append(value_696)
                                        value_697 = _roots.keep(_Vector([value_696], 1))
                                        local_t2p_l519_8cffd8b1b1_697 = _roots.bind(_Cell(value_697))
                                    value_699 = _roots.keep(local_t2p_l519_8cffd8b1b1_697)
                                    value_700 = value_699
                                value_701 = _Cell(value_700)
                                _stmt_stack[-1].append(value_701)
                                value_702 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_576, value_578, value_580, value_701)
                                _stmt_stack[-1].append(value_702)
                                value_703 = value_702
                            value_553 = value_703
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_704 = local_t2p_l468_2160f67ed6_7.get()
                        _stmt_stack[-1].append(value_704)
                        value_705 = _Cell(value_704)
                        _stmt_stack[-1].append(value_705)
                        value_706 = _Cell("dispatchFromDevtools")
                        _stmt_stack[-1].append(value_706)
                        value_707 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_705, value_706)
                        _stmt_stack[-1].append(value_707)
                        local_t2p_l520_24a0ed1c81_707 = value_707
                        _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_707)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_709 = local_t2p_l520_24a0ed1c81_707
                    value_710 = _Cell(value_709)
                    _stmt_stack[-1].append(value_710)
                    value_711 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_710)
                    if value_711:
                        value_713 = local_t2p_l468_2160f67ed6_7.get()
                        _stmt_stack[-1].append(value_713)
                        value_714 = _Cell(value_713)
                        _stmt_stack[-1].append(value_714)
                        value_715 = _Cell("dispatch")
                        _stmt_stack[-1].append(value_715)
                        value_716 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_714, value_715)
                        _stmt_stack[-1].append(value_716)
                        value_717 = _Cell(value_716)
                        _stmt_stack[-1].append(value_717)
                        value_718 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_717)
                        value_719 = value_718
                        value_720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_719,))
                        _stmt_stack[-1].append(value_720)
                        value_721 = _Cell(value_720)
                        _stmt_stack[-1].append(value_721)
                        value_722 = "function"
                        value_723 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_722,))
                        _stmt_stack[-1].append(value_723)
                        value_724 = _Cell(value_723)
                        _stmt_stack[-1].append(value_724)
                        value_725 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_721, value_724)
                        value_726 = value_725
                        value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_726,))
                        _stmt_stack[-1].append(value_727)
                        value_712 = value_727
                    else:
                        value_728 = local_t2p_l520_24a0ed1c81_707
                        value_712 = value_728
                    value_729 = _roots.keep(value_712)
                value_730 = _Cell(value_729)
                _stmt_stack[-1].append(value_730)
                value_731 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_730)
                if value_731:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_732 = _Cell("didWarnAboutReservedActionType")
                            _stmt_stack[-1].append(value_732)
                            value_733 = _Cell(True)
                            _stmt_stack[-1].append(value_733)
                            value_734 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_732, value_733)
                            _stmt_stack[-1].append(value_734)
                            local_t2p_l521_fb7dbd9e24_734 = value_734
                            _roots.scopes[-1].append(local_t2p_l521_fb7dbd9e24_734)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_736 = _Cell("originalDispatch")
                            _stmt_stack[-1].append(value_736)
                            value_737 = _Cell(False)
                            _stmt_stack[-1].append(value_737)
                            value_738 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_736, value_737)
                            _stmt_stack[-1].append(value_738)
                            local_t2p_l522_60f1e343f3_738 = value_738
                            _roots.scopes[-1].append(local_t2p_l522_60f1e343f3_738)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_740 = local_t2p_l521_fb7dbd9e24_734
                            value_741 = _Cell(value_740)
                            _stmt_stack[-1].append(value_741)
                            value_742 = False
                            value_743 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_742,))
                            _stmt_stack[-1].append(value_743)
                            value_744 = _Cell(value_743)
                            _stmt_stack[-1].append(value_744)
                            value_745 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_741, value_744)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_746 = local_t2p_l522_60f1e343f3_738
                            value_747 = _Cell(value_746)
                            _stmt_stack[-1].append(value_747)
                            value_748 = local_t2p_l468_2160f67ed6_7.get()
                            _stmt_stack[-1].append(value_748)
                            value_749 = _Cell(value_748)
                            _stmt_stack[-1].append(value_749)
                            value_750 = _Cell("dispatch")
                            _stmt_stack[-1].append(value_750)
                            value_751 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_749, value_750)
                            _stmt_stack[-1].append(value_751)
                            value_752 = _Cell(value_751)
                            _stmt_stack[-1].append(value_752)
                            value_753 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_747, value_752)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                    value_754 = local_t2p_l468_2160f67ed6_7.get()
                                    local_t2p_l523_dc52ff6926_754 = value_754
                                    _roots.scopes[-1].append(local_t2p_l523_dc52ff6926_754)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                try:
                                    value_756 = "dispatch"
                                    value_757 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_756,))
                                    local_t2p_l524_fe15ee999e_757 = value_757
                                    _roots.scopes[-1].append(local_t2p_l524_fe15ee999e_757)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_759 = _Cell("")
                                        _stmt_stack[-1].append(value_759)
                                        value_760 = _Cell(0.0)
                                        _stmt_stack[-1].append(value_760)
                                        value_761 = _Cell("")
                                        _stmt_stack[-1].append(value_761)
                                        value_762 = _Cell(False)
                                        _stmt_stack[-1].append(value_762)
                                        value_763 = _Cell(True)
                                        _stmt_stack[-1].append(value_763)
                                        value_764 = local_t2p_l521_fb7dbd9e24_734
                                        value_765 = _Cell(value_764)
                                        _stmt_stack[-1].append(value_765)
                                        value_766 = local_t2p_l522_60f1e343f3_738
                                        value_767 = _Cell(value_766)
                                        _stmt_stack[-1].append(value_767)
                                        def value_768(capture0, capture1):
                                            def invoke(argument2, argument3, argument4, argument5):
                                                return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e8f0183da7(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                            def clone():
                                                value_769 = capture0.get()
                                                value_770 = _Cell(value_769)
                                                value_771 = capture1.get()
                                                value_772 = _Cell(value_771)
                                                return value_768(value_770, value_772)
                                            return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e8f0183da7, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_e8f0183da7), (state, capture0, capture1,))
                                        value_773 = _roots.keep(value_768(value_765, value_767))
                                        value_774 = _Cell(value_773)
                                        _stmt_stack[-1].append(value_774)
                                        value_775 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_759, value_760, value_761, value_762, value_763, value_774)
                                        _stmt_stack[-1].append(value_775)
                                        local_t2p_l525_a3d70e171d_775 = value_775
                                        _roots.scopes[-1].append(local_t2p_l525_a3d70e171d_775)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_777 = local_t2p_l523_dc52ff6926_754
                                        value_778 = _Cell(value_777)
                                        _stmt_stack[-1].append(value_778)
                                        value_779 = local_t2p_l524_fe15ee999e_757
                                        value_780 = _Cell(value_779)
                                        _stmt_stack[-1].append(value_780)
                                        value_781 = local_t2p_l525_a3d70e171d_775
                                        value_782 = _Cell(value_781)
                                        _stmt_stack[-1].append(value_782)
                                        value_783 = _Cell(True)
                                        _stmt_stack[-1].append(value_783)
                                        value_784 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_778, value_780, value_782, value_783)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_785 = local_t2p_l525_a3d70e171d_775
                                    value_786 = value_785
                                value_787 = _roots.keep(value_786)
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_788 = local_t2p_l474_1c07885d0b_31
                        value_789 = _Cell(value_788)
                        _stmt_stack[-1].append(value_789)
                        value_790 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_789)
                        _stmt_stack[-1].append(value_790)
                        local_t2p_l526_573d1a5220_790 = value_790
                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_790)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_792 = local_t2p_l526_573d1a5220_790
                        value_793 = _Cell(value_792)
                        _stmt_stack[-1].append(value_793)
                        value_794 = "subscribe"
                        value_795 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_794,))
                        _stmt_stack[-1].append(value_795)
                        value_796 = _Cell(value_795)
                        _stmt_stack[-1].append(value_796)
                        value_797 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_793, value_796)
                        _stmt_stack[-1].append(value_797)
                        local_t2p_l527_e0c5459c24_797 = value_797
                        _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_797)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_799 = local_t2p_l526_573d1a5220_790
                        value_800 = _Cell(value_799)
                        _stmt_stack[-1].append(value_800)
                        value_801 = local_t2p_l527_e0c5459c24_797
                        value_802 = _Cell(value_801)
                        _stmt_stack[-1].append(value_802)
                        value_803 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_800, value_802)
                        _stmt_stack[-1].append(value_803)
                        local_t2p_l528_c499f3437c_803 = value_803
                        _roots.scopes[-1].append(local_t2p_l528_c499f3437c_803)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_805 = local_t2p_l528_c499f3437c_803
                    value_806 = _Cell(value_805)
                    _stmt_stack[-1].append(value_806)
                    value_807 = local_t2p_l526_573d1a5220_790
                    value_808 = _Cell(value_807)
                    _stmt_stack[-1].append(value_808)
                    value_809 = local_t2p_l527_e0c5459c24_797
                    value_810 = _Cell(value_809)
                    _stmt_stack[-1].append(value_810)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_811 = _Cell("")
                            _stmt_stack[-1].append(value_811)
                            value_812 = _Cell(1.0)
                            _stmt_stack[-1].append(value_812)
                            value_813 = _Cell("")
                            _stmt_stack[-1].append(value_813)
                            value_814 = _Cell(False)
                            _stmt_stack[-1].append(value_814)
                            value_815 = _Cell(True)
                            _stmt_stack[-1].append(value_815)
                            value_816 = local_t2p_l468_2160f67ed6_7.get()
                            _stmt_stack[-1].append(value_816)
                            value_817 = _Cell(value_816)
                            _stmt_stack[-1].append(value_817)
                            value_818 = local_t2p_l471_c83676c4ec_19
                            value_819 = _Cell(value_818)
                            _stmt_stack[-1].append(value_819)
                            value_820 = local_t2p_l472_0e053d156a_23
                            value_821 = _Cell(value_820)
                            _stmt_stack[-1].append(value_821)
                            value_822 = local_t2p_l474_1c07885d0b_31
                            value_823 = _Cell(value_822)
                            _stmt_stack[-1].append(value_823)
                            value_824 = local_t2p_l476_ffeb3cef7b_39
                            value_825 = _Cell(value_824)
                            _stmt_stack[-1].append(value_825)
                            value_826 = local_t2p_l477_c38470c0d3_43
                            value_827 = _Cell(value_826)
                            _stmt_stack[-1].append(value_827)
                            value_828 = local_t2p_l478_ae37251f97_47.get()
                            _stmt_stack[-1].append(value_828)
                            value_829 = _Cell(value_828)
                            _stmt_stack[-1].append(value_829)
                            def value_830(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7, argument8, argument9, argument10):
                                    return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_b118efadb9(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                                def clone():
                                    value_831 = capture0.get()
                                    value_832 = _storage._copy_e18b50ad06c684(value_831, True)
                                    value_833 = _Cell(value_832)
                                    value_834 = capture1.get()
                                    value_835 = _Cell(value_834)
                                    value_836 = capture2.get()
                                    value_837 = _Cell(value_836)
                                    value_838 = capture3.get()
                                    value_839 = _Cell(value_838)
                                    value_840 = capture4.get()
                                    value_841 = _Cell(value_840)
                                    value_842 = capture5.get()
                                    value_843 = _Cell(value_842)
                                    value_844 = capture6.get()
                                    value_845 = _Cell(value_844)
                                    return value_830(value_833, value_835, value_837, value_839, value_841, value_843, value_845)
                                return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_b118efadb9, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_b118efadb9), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_846 = _roots.keep(value_830(value_817, value_819, value_821, value_823, value_825, value_827, value_829))
                            value_847 = _Cell(value_846)
                            _stmt_stack[-1].append(value_847)
                            value_848 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_811, value_812, value_813, value_814, value_815, value_847)
                            _stmt_stack[-1].append(value_848)
                            value_849 = _Cell(value_848)
                            _stmt_stack[-1].append(value_849)
                            value_850 = _roots.keep(_Vector([value_849], 1))
                            local_t2p_l529_e1ecbfe862_850 = _roots.bind(_Cell(value_850))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_852 = _roots.keep(local_t2p_l529_e1ecbfe862_850)
                        value_853 = value_852
                    value_854 = _Cell(value_853)
                    _stmt_stack[-1].append(value_854)
                    value_855 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_806, value_808, value_810, value_854)
                    _stmt_stack[-1].append(value_855)
                    value_856 = value_855
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_857 = local_t2p_l478_ae37251f97_47.get()
                _stmt_stack[-1].append(value_857)
                value_858 = _Cell(value_857)
                _stmt_stack[-1].append(value_858)
                value_859 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_858)
                _stmt_stack[-1].append(value_859)
                raise _Return(value_859)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_860 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_860)
                raise _Return(value_860)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f = False
def fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f(state, local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, local_t2p_l567_87123bd059_2, local_t2p_l568_4d938ee070_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f, unit_88a0b801dd28, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_7 as unit_88a0b801dd28
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_e1d48e2e2f = True
    with state._heap.frame(state, (local_t2p_l565_579a05e406_0, local_t2p_l566_9f1d9cc683_1, local_t2p_l567_87123bd059_2, local_t2p_l568_4d938ee070_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l568_4d938ee070_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l565_579a05e406_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l566_9f1d9cc683_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l568_4d938ee070_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l568_4d938ee070_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_88a0b801dd28.fn____npm_cache_packages_087394cbb9aede56c3_43cf6df4cc(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_f821e889cd = False
def fn____npm_cache_packages_087394cbb9aede56c3_f821e889cd(state, local_t2p_l591_f4ccb114d8_0, local_t2p_l592_8741627745_1, local_t2p_l593_49880a0aff_2, local_t2p_l594_2eb9e74e20_3, local_t2p_l595_702cd2a90c_4, local_t2p_l596_a29b823e1a_5, local_t2p_l597_1c17ea01e4_6, local_t2p_l598_9c43c683aa_7):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_f821e889cd"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_f821e889cd, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_963d89728c4c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_f821e889cd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_9 as unit_963d89728c4c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_f821e889cd = True
    with state._heap.frame(state, (local_t2p_l591_f4ccb114d8_0, local_t2p_l592_8741627745_1, local_t2p_l593_49880a0aff_2, local_t2p_l594_2eb9e74e20_3, local_t2p_l595_702cd2a90c_4, local_t2p_l596_a29b823e1a_5, local_t2p_l597_1c17ea01e4_6, local_t2p_l598_9c43c683aa_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("listener")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l599_5709d435a3_11 = value_11
                _roots.scopes[-1].append(local_t2p_l599_5709d435a3_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l599_5709d435a3_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l596_a29b823e1a_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_16)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l597_1c17ea01e4_6.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                if value_20:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_21 = _Cell("equalityFn")
                            _stmt_stack[-1].append(value_21)
                            value_22 = _Cell(False)
                            _stmt_stack[-1].append(value_22)
                            value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                            _stmt_stack[-1].append(value_23)
                            local_t2p_l600_fe6a3b0fe8_23 = value_23
                            _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_25 = _Cell("currentSlice")
                            _stmt_stack[-1].append(value_25)
                            value_26 = _Cell(True)
                            _stmt_stack[-1].append(value_26)
                            value_27 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_25, value_26)
                            _stmt_stack[-1].append(value_27)
                            local_t2p_l601_17bd24895f_27 = value_27
                            _roots.scopes[-1].append(local_t2p_l601_17bd24895f_27)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l600_fe6a3b0fe8_23
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l598_9c43c683aa_7.get()
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_32, value_34)
                                    value_36 = value_35
                                    value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_36,))
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell(value_37)
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                                    if value_39:
                                        def value_41():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_42 = 0.0
                                                    value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_42,))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_44)
                                                value_45 = value_44
                                            return value_45
                                        value_46 = _roots.keep(value_41())
                                        value_40 = value_46
                                    else:
                                        value_47 = local_t2p_l598_9c43c683aa_7.get()
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = _Cell("equalityFn")
                                        _stmt_stack[-1].append(value_49)
                                        value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_40 = value_50
                                    local_t2p_l602_35ad8f350d_50 = value_40
                                    _roots.scopes[-1].append(local_t2p_l602_35ad8f350d_50)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_52 = local_t2p_l602_35ad8f350d_50
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_53)
                                if value_54:
                                    value_56 = local_t2p_l602_35ad8f350d_50
                                    value_55 = value_56
                                else:
                                    value_57 = _Cell("Object")
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(True)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_57, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = _Cell("is")
                                    _stmt_stack[-1].append(value_61)
                                    value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_55 = value_62
                                value_63 = _roots.keep(value_55)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_30, value_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_66 = local_t2p_l601_17bd24895f_27
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l596_a29b823e1a_5.get()
                            _stmt_stack[-1].append(value_68)
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_70)
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_72 = local_t2p_l591_f4ccb114d8_0.get()
                                            local_t2p_l603_659002e41b_72 = value_72
                                            _roots.scopes[-1].append(local_t2p_l603_659002e41b_72)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_74 = local_t2p_l603_659002e41b_72
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = "getState"
                                            value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                            _stmt_stack[-1].append(value_77)
                                            value_78 = _Cell(value_77)
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                                            _stmt_stack[-1].append(value_79)
                                            local_t2p_l604_5c73495b6a_79 = value_79
                                            _roots.scopes[-1].append(local_t2p_l604_5c73495b6a_79)
                                        with _roots.heap.statement_context:
                                            value_81 = local_t2p_l603_659002e41b_72
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = local_t2p_l604_5c73495b6a_79
                                            value_84 = _Cell(value_83)
                                            _stmt_stack[-1].append(value_84)
                                            value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                                            _stmt_stack[-1].append(value_85)
                                            local_t2p_l605_f3210bc4db_85 = value_85
                                            _roots.scopes[-1].append(local_t2p_l605_f3210bc4db_85)
                                        value_87 = local_t2p_l605_f3210bc4db_85
                                        value_88 = _Cell(value_87)
                                        _stmt_stack[-1].append(value_88)
                                        value_89 = local_t2p_l603_659002e41b_72
                                        value_90 = _Cell(value_89)
                                        _stmt_stack[-1].append(value_90)
                                        value_91 = local_t2p_l604_5c73495b6a_79
                                        value_92 = _Cell(value_91)
                                        _stmt_stack[-1].append(value_92)
                                        def value_93():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_94 = _Vector([], 0)
                                                    local_t2p_l606_548bfca67e_94 = _roots.bind(_Cell(value_94))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_96 = _roots.keep(local_t2p_l606_548bfca67e_94)
                                                value_97 = value_96
                                            return value_97
                                        value_98 = _roots.keep(value_93())
                                        value_99 = _Cell(value_98)
                                        _stmt_stack[-1].append(value_99)
                                        value_100 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_99)
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = value_100
                                    value_102 = _Cell(value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _roots.keep(_Vector([value_102], 1))
                                    local_t2p_l607_d1388aeabe_103 = _roots.bind(_Cell(value_103))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_105 = _roots.keep(local_t2p_l607_d1388aeabe_103)
                                value_106 = value_105
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell("selector")
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(True)
                            _stmt_stack[-1].append(value_109)
                            value_110 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_69, value_71, value_107, value_108, value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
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
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_113 = _Cell("listener")
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_114)
                                        value_115 = _Cell("")
                                        _stmt_stack[-1].append(value_115)
                                        value_116 = _Cell(False)
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(True)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = local_t2p_l596_a29b823e1a_5.get()
                                        _stmt_stack[-1].append(value_118)
                                        value_119 = _Cell(value_118)
                                        _stmt_stack[-1].append(value_119)
                                        value_120 = local_t2p_l597_1c17ea01e4_6.get()
                                        _stmt_stack[-1].append(value_120)
                                        value_121 = _Cell(value_120)
                                        _stmt_stack[-1].append(value_121)
                                        value_122 = local_t2p_l600_fe6a3b0fe8_23
                                        value_123 = _Cell(value_122)
                                        _stmt_stack[-1].append(value_123)
                                        value_124 = local_t2p_l601_17bd24895f_27
                                        value_125 = _Cell(value_124)
                                        _stmt_stack[-1].append(value_125)
                                        def value_126(capture0, capture1, capture2, capture3):
                                            def invoke(argument4, argument5, argument6, argument7):
                                                return unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                            def clone():
                                                value_127 = capture0.get()
                                                value_128 = _storage._copy_e18b50ad06c684(value_127, True)
                                                value_129 = _Cell(value_128)
                                                value_130 = capture1.get()
                                                value_131 = _storage._copy_e18b50ad06c684(value_130, True)
                                                value_132 = _Cell(value_131)
                                                value_133 = capture2.get()
                                                value_134 = _Cell(value_133)
                                                value_135 = capture3.get()
                                                value_136 = _Cell(value_135)
                                                return value_126(value_129, value_132, value_134, value_136)
                                            return _Function(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106, invoke, clone, state._function_code(unit_963d89728c4c.fn____npm_cache_packages_087394cbb9aede56c3_3bf0b70106), (state, capture0, capture1, capture2, capture3,))
                                        value_137 = _roots.keep(value_126(value_119, value_121, value_123, value_125))
                                        value_138 = _Cell(value_137)
                                        _stmt_stack[-1].append(value_138)
                                        value_139 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_113, value_114, value_115, value_116, value_117, value_138)
                                        _stmt_stack[-1].append(value_139)
                                        local_t2p_l608_0813a5c274_139 = value_139
                                        _roots.scopes[-1].append(local_t2p_l608_0813a5c274_139)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_141 = local_t2p_l599_5709d435a3_11
                                        value_142 = _Cell(value_141)
                                        _stmt_stack[-1].append(value_142)
                                        value_143 = local_t2p_l608_0813a5c274_139
                                        value_144 = _Cell(value_143)
                                        _stmt_stack[-1].append(value_144)
                                        value_145 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_142, value_144)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_146 = local_t2p_l608_0813a5c274_139
                                    value_147 = value_146
                                value_148 = _roots.keep(value_147)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_149 = local_t2p_l598_9c43c683aa_7.get()
                            _stmt_stack[-1].append(value_149)
                            value_150 = _Cell(value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            _stmt_stack[-1].append(value_151)
                            value_152 = _Cell(value_151)
                            _stmt_stack[-1].append(value_152)
                            value_153 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_150, value_152)
                            value_154 = value_153
                            value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_154,))
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                            if value_157:
                                with _roots.heap.scope_context:
                                    try:
                                        value_159 = 0.0
                                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_159,))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_161)
                                    value_162 = value_161
                                value_158 = value_162
                            else:
                                value_163 = local_t2p_l598_9c43c683aa_7.get()
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell("fireImmediately")
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                                _stmt_stack[-1].append(value_166)
                                value_158 = value_166
                            value_167 = _Cell(value_158)
                            _stmt_stack[-1].append(value_167)
                            value_168 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_167)
                            if value_168:
                                _stmt_stack.append([])
                                try:
                                    value_169 = local_t2p_l597_1c17ea01e4_6.get()
                                    _stmt_stack[-1].append(value_169)
                                    value_170 = _Cell(value_169)
                                    _stmt_stack[-1].append(value_170)
                                    value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_171)
                                    value_172 = _Cell(value_171)
                                    _stmt_stack[-1].append(value_172)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_173 = local_t2p_l601_17bd24895f_27
                                            value_174 = _Cell(value_173)
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_174)
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = local_t2p_l601_17bd24895f_27
                                            value_178 = _Cell(value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                            _stmt_stack[-1].append(value_179)
                                            value_180 = _Cell(value_179)
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = _roots.keep(_Vector([value_176, value_180], 2))
                                            local_t2p_l609_8eb6f84026_181 = _roots.bind(_Cell(value_181))
                                        value_183 = _roots.keep(local_t2p_l609_8eb6f84026_181)
                                        value_184 = value_183
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell("optListener")
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = _Cell(True)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_170, value_172, value_185, value_186, value_187)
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
                value_189 = local_t2p_l592_8741627745_1.get()
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_190)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell(value_191)
                _stmt_stack[-1].append(value_192)
                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(value_193)
                _stmt_stack[-1].append(value_194)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_195 = local_t2p_l599_5709d435a3_11
                        value_196 = _Cell(value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _roots.keep(_Vector([value_198], 1))
                        local_t2p_l610_8fcb7e5587_199 = _roots.bind(_Cell(value_199))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_201 = _roots.keep(local_t2p_l610_8fcb7e5587_199)
                    value_202 = value_201
                value_203 = _Cell(value_202)
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell("origSubscribe")
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell(True)
                _stmt_stack[-1].append(value_205)
                value_206 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_192, value_194, value_203, value_204, value_205)
                _stmt_stack[-1].append(value_206)
                _roots.operands[0].append(value_206)
                return value_206
            except (_Return, _Thrown) as _stmt_error:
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
                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_207)
                return value_207
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_02df9bf473 = False
def fn____npm_cache_packages_087394cbb9aede56c3_02df9bf473(state, local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, local_t2p_l689_b1b645e8d3_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_02df9bf473"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_02df9bf473, unit_232313f05355, unit_2f2b66fd17c0, unit_4d89f1d7a209, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_02df9bf473:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_b as unit_2f2b66fd17c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_02df9bf473 = True
    with state._heap.frame(state, (local_t2p_l684_6b13b4dad6_0, local_t2p_l685_bed57af6b0_1, local_t2p_l686_92366ffb5a_2, local_t2p_l687_bc56bf406b_3, local_t2p_l688_493fa9e565_4, local_t2p_l689_b1b645e8d3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("_a")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l690_e5fb00f723_9 = value_9
                _roots.scopes[-1].append(local_t2p_l690_e5fb00f723_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l690_e5fb00f723_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_14)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_16 = _Cell("parse")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l691_23161ab220_18 = value_18
                _roots.scopes[-1].append(local_t2p_l691_23161ab220_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("str")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l692_134db50d7d_22 = value_22
                _roots.scopes[-1].append(local_t2p_l692_134db50d7d_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = local_t2p_l691_23161ab220_18
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("parse")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell("")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l684_6b13b4dad6_0.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                def value_33(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_34 = capture0.get()
                        value_35 = _storage._copy_e18b50ad06c684(value_34, True)
                        value_36 = _Cell(value_35)
                        return value_33(value_36)
                    return _Function(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883, invoke, clone, state._function_code(unit_2f2b66fd17c0.fn____npm_cache_packages_087394cbb9aede56c3_bc23c8b883), (state, capture0,))
                value_37 = _roots.keep(value_33(value_32))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_26, value_27, value_28, value_29, value_30, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_25, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l692_134db50d7d_22
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_44 = local_t2p_l685_bed57af6b0_1.get()
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(value_44)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l693_291882e2f9_46 = value_46
                                    _roots.scopes[-1].append(local_t2p_l693_291882e2f9_46)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_48 = local_t2p_l693_291882e2f9_46
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = "getItem"
                                    value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = _Cell(value_51)
                                    _stmt_stack[-1].append(value_52)
                                    value_53 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_49, value_52)
                                    _stmt_stack[-1].append(value_53)
                                    local_t2p_l694_4663863b8a_53 = value_53
                                    _roots.scopes[-1].append(local_t2p_l694_4663863b8a_53)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_55 = local_t2p_l693_291882e2f9_46
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l694_4663863b8a_53
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_56, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    local_t2p_l695_c036deef79_59 = value_59
                                    _roots.scopes[-1].append(local_t2p_l695_c036deef79_59)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_61 = local_t2p_l695_c036deef79_59
                                value_62 = _Cell(value_61)
                                _stmt_stack[-1].append(value_62)
                                value_63 = local_t2p_l693_291882e2f9_46
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = local_t2p_l694_4663863b8a_53
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                with _roots.heap.scope_context:
                                    try:
                                        value_67 = local_t2p_l689_b1b645e8d3_5.get()
                                        value_68 = _Cell(value_67)
                                        value_69 = _Vector([value_68], 1)
                                        local_t2p_l696_cdc11a75b6_69 = _roots.bind(_Cell(value_69))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_71 = _roots.keep(local_t2p_l696_cdc11a75b6_69)
                                    value_72 = value_71
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_62, value_64, value_66, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = value_74
                            local_t2p_l697_7c5a81d2ed_75 = value_75
                            _roots.scopes[-1].append(local_t2p_l697_7c5a81d2ed_75)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_77 = local_t2p_l690_e5fb00f723_9
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = local_t2p_l697_7c5a81d2ed_75
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_78, value_80)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_82 = local_t2p_l697_7c5a81d2ed_75
                        value_83 = value_82
                    value_84 = _roots.keep(value_83)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_85, value_87)
                value_89 = not (value_88)
                value_90 = value_89
                value_91 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_90,))
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_92)
                if value_93:
                    value_95 = local_t2p_l690_e5fb00f723_9
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                    _stmt_stack[-1].append(value_97)
                    value_94 = value_97
                else:
                    value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_98)
                    value_94 = value_98
                value_99 = _Cell(value_94)
                _stmt_stack[-1].append(value_99)
                value_100 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_99)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_101 = local_t2p_l692_134db50d7d_22
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("Promise")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(True)
                _stmt_stack[-1].append(value_106)
                value_107 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_105, value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                value_109 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_104, value_108)
                value_110 = value_109
                value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_110,))
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_112)
                if value_113:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_114 = local_t2p_l692_134db50d7d_22
                                value_115 = _Cell(value_114)
                                _stmt_stack[-1].append(value_115)
                                value_116 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_115)
                                _stmt_stack[-1].append(value_116)
                                local_t2p_l698_842daee19c_116 = value_116
                                _roots.scopes[-1].append(local_t2p_l698_842daee19c_116)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_118 = local_t2p_l698_842daee19c_116
                                value_119 = _Cell(value_118)
                                _stmt_stack[-1].append(value_119)
                                value_120 = "then"
                                value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell(value_121)
                                _stmt_stack[-1].append(value_122)
                                value_123 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_119, value_122)
                                _stmt_stack[-1].append(value_123)
                                local_t2p_l699_7be156771c_123 = value_123
                                _roots.scopes[-1].append(local_t2p_l699_7be156771c_123)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_125 = local_t2p_l698_842daee19c_116
                                value_126 = _Cell(value_125)
                                _stmt_stack[-1].append(value_126)
                                value_127 = local_t2p_l699_7be156771c_123
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_126, value_128)
                                _stmt_stack[-1].append(value_129)
                                local_t2p_l700_7aaa304b72_129 = value_129
                                _roots.scopes[-1].append(local_t2p_l700_7aaa304b72_129)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_131 = local_t2p_l700_7aaa304b72_129
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l698_842daee19c_116
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l699_7be156771c_123
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l691_23161ab220_18
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = _roots.keep(_Vector([value_140], 1))
                                    local_t2p_l701_5f794eb7c4_141 = _roots.bind(_Cell(value_141))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_143 = _roots.keep(local_t2p_l701_5f794eb7c4_141)
                                value_144 = value_143
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_132, value_134, value_136, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = value_146
                        _roots.operands[0].append(value_147)
                        return value_147
                    except (_Return, _Thrown) as _stmt_error:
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
                value_148 = local_t2p_l691_23161ab220_18
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_154 = local_t2p_l692_134db50d7d_22
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = _Cell(value_156)
                        _stmt_stack[-1].append(value_157)
                        value_158 = _roots.keep(_Vector([value_157], 1))
                        local_t2p_l702_aeca9e656a_158 = _roots.bind(_Cell(value_158))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_160 = _roots.keep(local_t2p_l702_aeca9e656a_158)
                    value_161 = value_160
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("parse")
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(True)
                _stmt_stack[-1].append(value_164)
                value_165 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_151, value_153, value_162, value_163, value_164)
                _stmt_stack[-1].append(value_165)
                _roots.operands[0].append(value_165)
                return value_165
            except (_Return, _Thrown) as _stmt_error:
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
                value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_166)
                return value_166
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_1afc77d61c = False
def fn____npm_cache_packages_087394cbb9aede56c3_1afc77d61c(state, local_t2p_l869_068c6b426f_0, local_t2p_l870_1c97df3b8c_1, local_t2p_l871_93477ab4a2_2, local_t2p_l872_b37558516d_3, local_t2p_l873_0f0d041dcc_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_1afc77d61c"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_1afc77d61c, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_1afc77d61c:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_1afc77d61c = True
    with state._heap.frame(state, (local_t2p_l869_068c6b426f_0, local_t2p_l870_1c97df3b8c_1, local_t2p_l871_93477ab4a2_2, local_t2p_l872_b37558516d_3, local_t2p_l873_0f0d041dcc_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    with _roots.heap.scope_context:
                        try:
                            value_6 = local_t2p_l873_0f0d041dcc_4.get()
                            local_t2p_l874_6b05b47c9c_6 = value_6
                            _roots.scopes[-1].append(local_t2p_l874_6b05b47c9c_6)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_8 = local_t2p_l869_068c6b426f_0.get()
                            _stmt_stack[-1].append(value_8)
                            value_9 = _Cell(value_8)
                            _stmt_stack[-1].append(value_9)
                            value_10 = local_t2p_l874_6b05b47c9c_6
                            value_11 = _Cell(value_10)
                            _stmt_stack[-1].append(value_11)
                            value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_9, value_11)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_13 = local_t2p_l874_6b05b47c9c_6
                        value_14 = value_13
                    value_15 = _roots.keep(value_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_16)
                return value_16
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182 = False
def fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182(state, local_t2p_l1228_8a8582b8d4_0, local_t2p_l1229_d26f282504_1, local_t2p_l1230_61b738fa33_2, local_t2p_l1231_ab187d4a51_3, local_t2p_l1232_a20fc405fc_4, local_t2p_l1233_02930c609c_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182, unit_d6ab9f6c6ccb
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_0 as unit_d6ab9f6c6ccb
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_80a8b06182 = True
    with state._heap.frame(state, (local_t2p_l1228_8a8582b8d4_0, local_t2p_l1229_d26f282504_1, local_t2p_l1230_61b738fa33_2, local_t2p_l1231_ab187d4a51_3, local_t2p_l1232_a20fc405fc_4, local_t2p_l1233_02930c609c_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1228_8a8582b8d4_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1229_d26f282504_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1233_02930c609c_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1230_61b738fa33_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1231_ab187d4a51_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_d6ab9f6c6ccb.fn____npm_cache_packages_087394cbb9aede56c3_218d2759ca(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4 = False
def fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4(state, local_t2p_l1303_885e366366_0, local_t2p_l1304_72c49bd72d_1, local_t2p_l1305_e2e8581b30_2, local_t2p_l1306_3a991e7162_3):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4, unit_5e223c5a54fc, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_c as unit_5e223c5a54fc
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_b9fa6d5da4 = True
    with state._heap.frame(state, (local_t2p_l1303_885e366366_0, local_t2p_l1304_72c49bd72d_1, local_t2p_l1305_e2e8581b30_2, local_t2p_l1306_3a991e7162_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1304_72c49bd72d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1306_3a991e7162_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1303_885e366366_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1306_3a991e7162_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1306_3a991e7162_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_5e223c5a54fc.fn____npm_cache_packages_087394cbb9aede56c3_d593d51063(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_ecb0fa8b7d = False
def fn____npm_cache_packages_087394cbb9aede56c3_ecb0fa8b7d(state, local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1494_94e871ed7a_3, local_t2p_l1495_4f1b626b35_4):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_ecb0fa8b7d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_ecb0fa8b7d, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_ecb0fa8b7d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_ecb0fa8b7d = True
    with state._heap.frame(state, (local_t2p_l1491_dd7adf9f24_0, local_t2p_l1492_348720cefc_1, local_t2p_l1493_3e03d262cd_2, local_t2p_l1494_94e871ed7a_3, local_t2p_l1495_4f1b626b35_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1495_4f1b626b35_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l1491_dd7adf9f24_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _roots.keep(_Vector([value_13], 1))
                        local_t2p_l1496_8947c97303_14 = _roots.bind(_Cell(value_14))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_16 = _roots.keep(local_t2p_l1496_8947c97303_14)
                    value_17 = value_16
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("cb")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(True)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_7, value_9, value_18, value_19, value_20)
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_dcc1083bda = False
def fn____npm_cache_packages_087394cbb9aede56c3_dcc1083bda(state, local_t2p_l1538_ad9b9c5e2f_0, local_t2p_l1539_13f4ece946_1, local_t2p_l1540_6320537a83_2, local_t2p_l1541_ba1e5be0e1_3, local_t2p_l1542_f50184dca6_4, local_t2p_l1543_5841177602_5, local_t2p_l1544_fd520a9449_6, local_t2p_l1545_5900c977cb_7, local_t2p_l1546_4e29da307b_8, local_t2p_l1547_fc82b9e6d7_9, local_t2p_l1548_6a253081ef_10, local_t2p_l1549_3e30524fd5_11, local_t2p_l1550_3ce6083f5f_12):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_dcc1083bda"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_dcc1083bda, unit_176a4f69985d, unit_232313f05355, unit_2abf66c5db29, unit_4d89f1d7a209, unit_51912b912434, unit_51fda80c043a, unit_8b118f05f99e, unit_958813c7e5b7, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cd8f1bf3f4c0, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_dcc1083bda:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_1 as unit_176a4f69985d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_4 as unit_2abf66c5db29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_d as unit_51912b912434
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_5 as unit_8b118f05f99e
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_e as unit_958813c7e5b7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_dcc1083bda = True
    with state._heap.frame(state, (local_t2p_l1538_ad9b9c5e2f_0, local_t2p_l1539_13f4ece946_1, local_t2p_l1540_6320537a83_2, local_t2p_l1541_ba1e5be0e1_3, local_t2p_l1542_f50184dca6_4, local_t2p_l1543_5841177602_5, local_t2p_l1544_fd520a9449_6, local_t2p_l1545_5900c977cb_7, local_t2p_l1546_4e29da307b_8, local_t2p_l1547_fc82b9e6d7_9, local_t2p_l1548_6a253081ef_10, local_t2p_l1549_3e30524fd5_11, local_t2p_l1550_3ce6083f5f_12,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_14 = _Cell("_a")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(True)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l1551_ca47dee3aa_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = local_t2p_l1551_ca47dee3aa_16.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_19, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = _Cell("_b")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(True)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l1552_aea2c7e525_25 = value_25
                _roots.scopes[-1].append(local_t2p_l1552_aea2c7e525_25)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_27 = local_t2p_l1552_aea2c7e525_25
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("postRehydrationCallback")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1553_65593a3de1_34 = value_34
                _roots.scopes[-1].append(local_t2p_l1553_65593a3de1_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l1544_fd520a9449_6.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_39)
                value_41 = not (value_40)
                value_42 = value_41
                value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_42,))
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                if value_45:
                    try:
                        value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_46)
                        return value_46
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
                    with _roots.heap.scope_context:
                        try:
                            value_47 = False
                            value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                            local_t2p_l1554_cf2f9aaa97_48 = value_48
                            _roots.scopes[-1].append(local_t2p_l1554_cf2f9aaa97_48)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_50 = local_t2p_l1541_ba1e5be0e1_3.get()
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l1554_cf2f9aaa97_48
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_51, value_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_55 = local_t2p_l1554_cf2f9aaa97_48
                        value_56 = value_55
                    value_57 = _roots.keep(value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_58 = local_t2p_l1542_f50184dca6_4.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l1555_c640b6518d_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l1555_c640b6518d_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l1555_c640b6518d_60
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = "forEach"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l1556_7a531d00b9_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l1556_7a531d00b9_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l1555_c640b6518d_60
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l1556_7a531d00b9_67
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l1557_d39b357e03_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l1557_d39b357e03_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l1557_d39b357e03_73
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l1555_c640b6518d_60
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l1556_7a531d00b9_67
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_81 = _Cell("")
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(1.0)
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell("")
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(False)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(True)
                            _stmt_stack[-1].append(value_85)
                            value_86 = local_t2p_l1539_13f4ece946_1.get()
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l1546_4e29da307b_8.get()
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            def value_90(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_afc21179f0(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_91 = capture0.get()
                                    value_92 = _storage._copy_e18b50ad06c684(value_91, True)
                                    value_93 = _Cell(value_92)
                                    value_94 = capture1.get()
                                    value_95 = _Cell(value_94)
                                    return value_90(value_93, value_95)
                                return _Function(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_afc21179f0, invoke, clone, state._function_code(unit_958813c7e5b7.fn____npm_cache_packages_087394cbb9aede56c3_afc21179f0), (state, capture0, capture1,))
                            value_96 = _roots.keep(value_90(value_87, value_89))
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_81, value_82, value_83, value_84, value_85, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _roots.keep(_Vector([value_99], 1))
                            local_t2p_l1558_54aa10e485_100 = _roots.bind(_Cell(value_100))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l1558_54aa10e485_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = local_t2p_l1553_65593a3de1_34
                value_108 = _Cell(value_107)
                _stmt_stack[-1].append(value_108)
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_109 = local_t2p_l1540_6320537a83_2.get()
                                    _stmt_stack[-1].append(value_109)
                                    value_110 = _Cell(value_109)
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell(value_111)
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = _Cell("onRehydrateStorage")
                                    _stmt_stack[-1].append(value_113)
                                    value_114 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_112, value_113)
                                    _stmt_stack[-1].append(value_114)
                                    local_t2p_l1559_4bd30f882e_114 = value_114
                                    _roots.scopes[-1].append(local_t2p_l1559_4bd30f882e_114)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_116 = local_t2p_l1552_aea2c7e525_25
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = local_t2p_l1559_4bd30f882e_114
                                    value_119 = _Cell(value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_117, value_119)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_121 = local_t2p_l1559_4bd30f882e_114
                                value_122 = value_121
                            value_123 = _roots.keep(value_122)
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_124, value_126)
                        value_128 = value_127
                        value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_128,))
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                        if value_131:
                            with _roots.heap.scope_context:
                                try:
                                    value_133 = 0.0
                                    value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_133,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_135)
                                value_136 = value_135
                            value_132 = value_136
                        else:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_137 = local_t2p_l1552_aea2c7e525_25
                                    value_138 = _Cell(value_137)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                                    _stmt_stack[-1].append(value_139)
                                    local_t2p_l1560_43509ccb20_139 = value_139
                                    _roots.scopes[-1].append(local_t2p_l1560_43509ccb20_139)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_141 = local_t2p_l1560_43509ccb20_139
                                    value_142 = _Cell(value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = "call"
                                    value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = _Cell(value_144)
                                    _stmt_stack[-1].append(value_145)
                                    value_146 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_142, value_145)
                                    _stmt_stack[-1].append(value_146)
                                    local_t2p_l1561_edcb7472f4_146 = value_146
                                    _roots.scopes[-1].append(local_t2p_l1561_edcb7472f4_146)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_148 = local_t2p_l1560_43509ccb20_139
                                    value_149 = _Cell(value_148)
                                    _stmt_stack[-1].append(value_149)
                                    value_150 = local_t2p_l1561_edcb7472f4_146
                                    value_151 = _Cell(value_150)
                                    _stmt_stack[-1].append(value_151)
                                    value_152 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_149, value_151)
                                    _stmt_stack[-1].append(value_152)
                                    local_t2p_l1562_371ed14b4b_152 = value_152
                                    _roots.scopes[-1].append(local_t2p_l1562_371ed14b4b_152)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_154 = local_t2p_l1562_371ed14b4b_152
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = local_t2p_l1560_43509ccb20_139
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = local_t2p_l1561_edcb7472f4_146
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_160 = local_t2p_l1540_6320537a83_2.get()
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _Cell(value_160)
                                        _stmt_stack[-1].append(value_161)
                                        value_162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = _Cell(value_162)
                                        _stmt_stack[-1].append(value_163)
                                        def value_164():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_165 = local_t2p_l1539_13f4ece946_1.get()
                                                        _stmt_stack[-1].append(value_165)
                                                        value_166 = _Cell(value_165)
                                                        _stmt_stack[-1].append(value_166)
                                                        value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_167)
                                                        value_168 = _Cell(value_167)
                                                        _stmt_stack[-1].append(value_168)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_169 = _Vector([], 0)
                                                                local_t2p_l1563_0b31a137e5_169 = _roots.bind(_Cell(value_169))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_171 = _roots.keep(local_t2p_l1563_0b31a137e5_169)
                                                            value_172 = value_171
                                                        value_173 = _Cell(value_172)
                                                        _stmt_stack[-1].append(value_173)
                                                        value_174 = _Cell("get")
                                                        _stmt_stack[-1].append(value_174)
                                                        value_175 = _Cell(True)
                                                        _stmt_stack[-1].append(value_175)
                                                        value_176 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_166, value_168, value_173, value_174, value_175)
                                                        _stmt_stack[-1].append(value_176)
                                                        local_t2p_l1564_e5776ec7dd_176 = value_176
                                                        _roots.scopes[-1].append(local_t2p_l1564_e5776ec7dd_176)
                                                    with _roots.heap.statement_context:
                                                        value_178 = local_t2p_l1551_ca47dee3aa_16.get()
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell(value_178)
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = local_t2p_l1564_e5776ec7dd_176
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_179, value_181)
                                                    value_183 = local_t2p_l1564_e5776ec7dd_176
                                                    value_184 = value_183
                                                value_185 = _roots.keep(value_184)
                                            return value_185
                                        value_186 = _roots.keep(value_164())
                                        value_187 = _Cell(value_186)
                                        _stmt_stack[-1].append(value_187)
                                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = _Cell(value_188)
                                        _stmt_stack[-1].append(value_189)
                                        value_190 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsLooseEqual_117412____4d80f3138b(state, value_187, value_189)
                                        value_191 = not (value_190)
                                        value_192 = value_191
                                        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_192,))
                                        _stmt_stack[-1].append(value_193)
                                        value_194 = _Cell(value_193)
                                        _stmt_stack[-1].append(value_194)
                                        value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_194)
                                        if value_195:
                                            value_197 = local_t2p_l1551_ca47dee3aa_16.get()
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = _Cell(value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_196 = value_199
                                        else:
                                            value_200 = local_t2p_l1546_4e29da307b_8.get()
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_201)
                                            _stmt_stack[-1].append(value_202)
                                            value_196 = value_202
                                        value_203 = _Cell(value_196)
                                        _stmt_stack[-1].append(value_203)
                                        value_204 = _roots.keep(_Vector([value_163, value_203], 2))
                                        local_t2p_l1565_1c867710b4_204 = _roots.bind(_Cell(value_204))
                                    value_206 = _roots.keep(local_t2p_l1565_1c867710b4_204)
                                    value_207 = value_206
                                value_208 = _Cell(value_207)
                                _stmt_stack[-1].append(value_208)
                                value_209 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_155, value_157, value_159, value_208)
                                _stmt_stack[-1].append(value_209)
                                value_210 = value_209
                            value_132 = value_210
                        local_t2p_l1566_95039040d1_210 = value_132
                        _roots.scopes[-1].append(local_t2p_l1566_95039040d1_210)
                    value_212 = local_t2p_l1566_95039040d1_210
                    value_213 = _Cell(value_212)
                    _stmt_stack[-1].append(value_213)
                    value_214 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_213)
                    if value_214:
                        value_216 = local_t2p_l1566_95039040d1_210
                        value_215 = value_216
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_217 = 0.0
                                value_218 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_217,))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_219 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_219)
                            value_220 = value_219
                        value_215 = value_220
                    value_221 = _roots.keep(value_215)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_108, value_222)
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_224():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_225 = state.global____npm_cache_packages_087394cbb9aede56c3_b1a88d6664.get()
                                                    _stmt_stack[-1].append(value_225)
                                                    value_226 = _Cell(value_225)
                                                    _stmt_stack[-1].append(value_226)
                                                    value_227 = _Cell("toThenable")
                                                    _stmt_stack[-1].append(value_227)
                                                    value_228 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_226, value_227)
                                                    _stmt_stack[-1].append(value_228)
                                                    value_229 = _Cell(value_228)
                                                    _stmt_stack[-1].append(value_229)
                                                    value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_230)
                                                    value_231 = _Cell(value_230)
                                                    _stmt_stack[-1].append(value_231)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_232 = local_t2p_l1544_fd520a9449_6.get()
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = _Cell(value_232)
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233)
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = _Cell(value_234)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = _Cell("getItem")
                                                                    _stmt_stack[-1].append(value_236)
                                                                    value_237 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_235, value_236)
                                                                    _stmt_stack[-1].append(value_237)
                                                                    local_t2p_l1567_78e24b75a8_237 = value_237
                                                                    _roots.scopes[-1].append(local_t2p_l1567_78e24b75a8_237)
                                                                with _roots.heap.statement_context:
                                                                    value_239 = local_t2p_l1567_78e24b75a8_237
                                                                    value_240 = _Cell(value_239)
                                                                    _stmt_stack[-1].append(value_240)
                                                                    value_241 = "bind"
                                                                    value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                                                                    _stmt_stack[-1].append(value_242)
                                                                    value_243 = _Cell(value_242)
                                                                    _stmt_stack[-1].append(value_243)
                                                                    value_244 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_240, value_243)
                                                                    _stmt_stack[-1].append(value_244)
                                                                    local_t2p_l1568_1f96886123_244 = value_244
                                                                    _roots.scopes[-1].append(local_t2p_l1568_1f96886123_244)
                                                                with _roots.heap.statement_context:
                                                                    value_246 = local_t2p_l1567_78e24b75a8_237
                                                                    value_247 = _Cell(value_246)
                                                                    _stmt_stack[-1].append(value_247)
                                                                    value_248 = local_t2p_l1568_1f96886123_244
                                                                    value_249 = _Cell(value_248)
                                                                    _stmt_stack[-1].append(value_249)
                                                                    value_250 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_247, value_249)
                                                                    _stmt_stack[-1].append(value_250)
                                                                    local_t2p_l1569_796877d639_250 = value_250
                                                                    _roots.scopes[-1].append(local_t2p_l1569_796877d639_250)
                                                                value_252 = local_t2p_l1569_796877d639_250
                                                                value_253 = _Cell(value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = local_t2p_l1567_78e24b75a8_237
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = local_t2p_l1568_1f96886123_244
                                                                value_257 = _Cell(value_256)
                                                                _stmt_stack[-1].append(value_257)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_258 = local_t2p_l1544_fd520a9449_6.get()
                                                                        _stmt_stack[-1].append(value_258)
                                                                        value_259 = _Cell(value_258)
                                                                        _stmt_stack[-1].append(value_259)
                                                                        value_260 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_259)
                                                                        _stmt_stack[-1].append(value_260)
                                                                        value_261 = _Cell(value_260)
                                                                        _stmt_stack[-1].append(value_261)
                                                                        value_262 = _roots.keep(_Vector([value_261], 1))
                                                                        local_t2p_l1570_7c3e50e5c3_262 = _roots.bind(_Cell(value_262))
                                                                    value_264 = _roots.keep(local_t2p_l1570_7c3e50e5c3_262)
                                                                    value_265 = value_264
                                                                value_266 = _Cell(value_265)
                                                                _stmt_stack[-1].append(value_266)
                                                                value_267 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_253, value_255, value_257, value_266)
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = value_267
                                                            value_269 = _Cell(value_268)
                                                            _stmt_stack[-1].append(value_269)
                                                            value_270 = _roots.keep(_Vector([value_269], 1))
                                                            local_t2p_l1571_b53a56d587_270 = _roots.bind(_Cell(value_270))
                                                        value_272 = _roots.keep(local_t2p_l1571_b53a56d587_270)
                                                        value_273 = value_272
                                                    value_274 = _Cell(value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    value_275 = _Cell("toThenable")
                                                    _stmt_stack[-1].append(value_275)
                                                    value_276 = _Cell(True)
                                                    _stmt_stack[-1].append(value_276)
                                                    value_277 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_229, value_231, value_274, value_275, value_276)
                                                    _stmt_stack[-1].append(value_277)
                                                    value_278 = _Cell(value_277)
                                                    _stmt_stack[-1].append(value_278)
                                                    value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_279)
                                                    value_280 = _Cell(value_279)
                                                    _stmt_stack[-1].append(value_280)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_281 = local_t2p_l1540_6320537a83_2.get()
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = _Cell(value_281)
                                                            _stmt_stack[-1].append(value_282)
                                                            value_283 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_282)
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = _Cell(value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = _Cell("name")
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_284, value_285)
                                                            _stmt_stack[-1].append(value_286)
                                                            value_287 = _Cell(value_286)
                                                            _stmt_stack[-1].append(value_287)
                                                            value_288 = _roots.keep(_Vector([value_287], 1))
                                                            local_t2p_l1572_4daf635c62_288 = _roots.bind(_Cell(value_288))
                                                        value_290 = _roots.keep(local_t2p_l1572_4daf635c62_288)
                                                        value_291 = value_290
                                                    value_292 = _Cell(value_291)
                                                    _stmt_stack[-1].append(value_292)
                                                    value_293 = _Cell("toThenable(...)")
                                                    _stmt_stack[-1].append(value_293)
                                                    value_294 = _Cell(True)
                                                    _stmt_stack[-1].append(value_294)
                                                    value_295 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_278, value_280, value_292, value_293, value_294)
                                                    _stmt_stack[-1].append(value_295)
                                                    local_t2p_l1573_d074ebd4a5_295 = value_295
                                                    _roots.scopes[-1].append(local_t2p_l1573_d074ebd4a5_295)
                                                _stmt_stack.append([])
                                                try:
                                                    value_297 = local_t2p_l1573_d074ebd4a5_295
                                                    value_298 = _Cell(value_297)
                                                    _stmt_stack[-1].append(value_298)
                                                    value_299 = "then"
                                                    value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                                                    _stmt_stack[-1].append(value_300)
                                                    value_301 = _Cell(value_300)
                                                    _stmt_stack[-1].append(value_301)
                                                    value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_298, value_301)
                                                    _stmt_stack[-1].append(value_302)
                                                    local_t2p_l1574_538c9becae_302 = value_302
                                                    _roots.scopes[-1].append(local_t2p_l1574_538c9becae_302)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_304 = local_t2p_l1573_d074ebd4a5_295
                                                    value_305 = _Cell(value_304)
                                                    _stmt_stack[-1].append(value_305)
                                                    value_306 = local_t2p_l1574_538c9becae_302
                                                    value_307 = _Cell(value_306)
                                                    _stmt_stack[-1].append(value_307)
                                                    value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_305, value_307)
                                                    _stmt_stack[-1].append(value_308)
                                                    local_t2p_l1575_20a0f2bf0e_308 = value_308
                                                    _roots.scopes[-1].append(local_t2p_l1575_20a0f2bf0e_308)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_310 = local_t2p_l1575_20a0f2bf0e_308
                                                value_311 = _Cell(value_310)
                                                _stmt_stack[-1].append(value_311)
                                                value_312 = local_t2p_l1573_d074ebd4a5_295
                                                value_313 = _Cell(value_312)
                                                _stmt_stack[-1].append(value_313)
                                                value_314 = local_t2p_l1574_538c9becae_302
                                                value_315 = _Cell(value_314)
                                                _stmt_stack[-1].append(value_315)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_316 = _Cell("")
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = _Cell("")
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = _Cell(False)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = _Cell(True)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = local_t2p_l1540_6320537a83_2.get()
                                                        _stmt_stack[-1].append(value_321)
                                                        value_322 = _Cell(value_321)
                                                        _stmt_stack[-1].append(value_322)
                                                        def value_323(capture0):
                                                            def invoke(argument1, argument2, argument3, argument4):
                                                                return unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                                            def clone():
                                                                value_324 = capture0.get()
                                                                value_325 = _Cell(value_324)
                                                                return value_323(value_325)
                                                            return _Function(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88, invoke, clone, state._function_code(unit_176a4f69985d.fn____npm_cache_packages_087394cbb9aede56c3_f328ee5d88), (state, capture0,))
                                                        value_326 = _roots.keep(value_323(value_322))
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_316, value_317, value_318, value_319, value_320, value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = _Cell(value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        value_330 = _roots.keep(_Vector([value_329], 1))
                                                        local_t2p_l1576_0335a5efcf_330 = _roots.bind(_Cell(value_330))
                                                    value_332 = _roots.keep(local_t2p_l1576_0335a5efcf_330)
                                                    value_333 = value_332
                                                value_334 = _Cell(value_333)
                                                _stmt_stack[-1].append(value_334)
                                                value_335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_311, value_313, value_315, value_334)
                                                _stmt_stack[-1].append(value_335)
                                                value_336 = value_335
                                            return value_336
                                        value_337 = _roots.keep(value_224())
                                        local_t2p_l1577_59efa7a20f_337 = value_337
                                        _roots.scopes[-1].append(local_t2p_l1577_59efa7a20f_337)
                                    _stmt_stack.append([])
                                    try:
                                        value_339 = local_t2p_l1577_59efa7a20f_337
                                        value_340 = _Cell(value_339)
                                        _stmt_stack[-1].append(value_340)
                                        value_341 = "then"
                                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                                        _stmt_stack[-1].append(value_342)
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_340, value_343)
                                        _stmt_stack[-1].append(value_344)
                                        local_t2p_l1578_7ac6d9586f_344 = value_344
                                        _roots.scopes[-1].append(local_t2p_l1578_7ac6d9586f_344)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_346 = local_t2p_l1577_59efa7a20f_337
                                        value_347 = _Cell(value_346)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = local_t2p_l1578_7ac6d9586f_344
                                        value_349 = _Cell(value_348)
                                        _stmt_stack[-1].append(value_349)
                                        value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_347, value_349)
                                        _stmt_stack[-1].append(value_350)
                                        local_t2p_l1579_8206e46504_350 = value_350
                                        _roots.scopes[-1].append(local_t2p_l1579_8206e46504_350)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_352 = local_t2p_l1579_8206e46504_350
                                    value_353 = _Cell(value_352)
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = local_t2p_l1577_59efa7a20f_337
                                    value_355 = _Cell(value_354)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = local_t2p_l1578_7ac6d9586f_344
                                    value_357 = _Cell(value_356)
                                    _stmt_stack[-1].append(value_357)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_358 = _Cell("")
                                            _stmt_stack[-1].append(value_358)
                                            value_359 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_359)
                                            value_360 = _Cell("")
                                            _stmt_stack[-1].append(value_360)
                                            value_361 = _Cell(False)
                                            _stmt_stack[-1].append(value_361)
                                            value_362 = _Cell(True)
                                            _stmt_stack[-1].append(value_362)
                                            value_363 = local_t2p_l1538_ad9b9c5e2f_0.get()
                                            _stmt_stack[-1].append(value_363)
                                            value_364 = _Cell(value_363)
                                            _stmt_stack[-1].append(value_364)
                                            value_365 = local_t2p_l1539_13f4ece946_1.get()
                                            _stmt_stack[-1].append(value_365)
                                            value_366 = _Cell(value_365)
                                            _stmt_stack[-1].append(value_366)
                                            value_367 = local_t2p_l1540_6320537a83_2.get()
                                            _stmt_stack[-1].append(value_367)
                                            value_368 = _Cell(value_367)
                                            _stmt_stack[-1].append(value_368)
                                            value_369 = local_t2p_l1545_5900c977cb_7.get()
                                            _stmt_stack[-1].append(value_369)
                                            value_370 = _Cell(value_369)
                                            _stmt_stack[-1].append(value_370)
                                            value_371 = local_t2p_l1546_4e29da307b_8.get()
                                            _stmt_stack[-1].append(value_371)
                                            value_372 = _Cell(value_371)
                                            _stmt_stack[-1].append(value_372)
                                            value_373 = local_t2p_l1547_fc82b9e6d7_9.get()
                                            _stmt_stack[-1].append(value_373)
                                            value_374 = _Cell(value_373)
                                            _stmt_stack[-1].append(value_374)
                                            def value_375(capture0, capture1, capture2, capture3, capture4, capture5):
                                                def invoke(argument6, argument7, argument8, argument9):
                                                    return unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                                def clone():
                                                    value_376 = capture0.get()
                                                    value_377 = _storage._copy_e18b50ad06c684(value_376, True)
                                                    value_378 = _Cell(value_377)
                                                    value_379 = capture1.get()
                                                    value_380 = _storage._copy_e18b50ad06c684(value_379, True)
                                                    value_381 = _Cell(value_380)
                                                    value_382 = capture2.get()
                                                    value_383 = _Cell(value_382)
                                                    value_384 = capture3.get()
                                                    value_385 = _Cell(value_384)
                                                    value_386 = capture4.get()
                                                    value_387 = _Cell(value_386)
                                                    value_388 = capture5.get()
                                                    value_389 = _Cell(value_388)
                                                    return value_375(value_378, value_381, value_383, value_385, value_387, value_389)
                                                return _Function(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379, invoke, clone, state._function_code(unit_2abf66c5db29.fn____npm_cache_packages_087394cbb9aede56c3_4dc2c69379), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                            value_390 = _roots.keep(value_375(value_364, value_366, value_368, value_370, value_372, value_374))
                                            value_391 = _Cell(value_390)
                                            _stmt_stack[-1].append(value_391)
                                            value_392 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_358, value_359, value_360, value_361, value_362, value_391)
                                            _stmt_stack[-1].append(value_392)
                                            value_393 = _Cell(value_392)
                                            _stmt_stack[-1].append(value_393)
                                            value_394 = _roots.keep(_Vector([value_393], 1))
                                            local_t2p_l1580_1909955480_394 = _roots.bind(_Cell(value_394))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_396 = _roots.keep(local_t2p_l1580_1909955480_394)
                                        value_397 = value_396
                                    value_398 = _Cell(value_397)
                                    _stmt_stack[-1].append(value_398)
                                    value_399 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_353, value_355, value_357, value_398)
                                    _stmt_stack[-1].append(value_399)
                                    value_400 = value_399
                                local_t2p_l1581_2d87df055c_400 = value_400
                                _roots.scopes[-1].append(local_t2p_l1581_2d87df055c_400)
                            _stmt_stack.append([])
                            try:
                                value_402 = local_t2p_l1581_2d87df055c_400
                                value_403 = _Cell(value_402)
                                _stmt_stack[-1].append(value_403)
                                value_404 = "then"
                                value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                _stmt_stack[-1].append(value_405)
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_403, value_406)
                                _stmt_stack[-1].append(value_407)
                                local_t2p_l1582_c8f5bd2fef_407 = value_407
                                _roots.scopes[-1].append(local_t2p_l1582_c8f5bd2fef_407)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_409 = local_t2p_l1581_2d87df055c_400
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = local_t2p_l1582_c8f5bd2fef_407
                                value_412 = _Cell(value_411)
                                _stmt_stack[-1].append(value_412)
                                value_413 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_410, value_412)
                                _stmt_stack[-1].append(value_413)
                                local_t2p_l1583_a645ce4491_413 = value_413
                                _roots.scopes[-1].append(local_t2p_l1583_a645ce4491_413)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_415 = local_t2p_l1583_a645ce4491_413
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = local_t2p_l1581_2d87df055c_400
                            value_418 = _Cell(value_417)
                            _stmt_stack[-1].append(value_418)
                            value_419 = local_t2p_l1582_c8f5bd2fef_407
                            value_420 = _Cell(value_419)
                            _stmt_stack[-1].append(value_420)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_421 = _Cell("")
                                    _stmt_stack[-1].append(value_421)
                                    value_422 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_422)
                                    value_423 = _Cell("")
                                    _stmt_stack[-1].append(value_423)
                                    value_424 = _Cell(False)
                                    _stmt_stack[-1].append(value_424)
                                    value_425 = _Cell(True)
                                    _stmt_stack[-1].append(value_425)
                                    value_426 = local_t2p_l1539_13f4ece946_1.get()
                                    _stmt_stack[-1].append(value_426)
                                    value_427 = _Cell(value_426)
                                    _stmt_stack[-1].append(value_427)
                                    value_428 = local_t2p_l1541_ba1e5be0e1_3.get()
                                    _stmt_stack[-1].append(value_428)
                                    value_429 = _Cell(value_428)
                                    _stmt_stack[-1].append(value_429)
                                    value_430 = local_t2p_l1543_5841177602_5.get()
                                    _stmt_stack[-1].append(value_430)
                                    value_431 = _Cell(value_430)
                                    _stmt_stack[-1].append(value_431)
                                    value_432 = local_t2p_l1547_fc82b9e6d7_9.get()
                                    _stmt_stack[-1].append(value_432)
                                    value_433 = _Cell(value_432)
                                    _stmt_stack[-1].append(value_433)
                                    value_434 = local_t2p_l1553_65593a3de1_34
                                    value_435 = _Cell(value_434)
                                    _stmt_stack[-1].append(value_435)
                                    def value_436(capture0, capture1, capture2, capture3, capture4):
                                        def invoke(argument5, argument6, argument7, argument8):
                                            return unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                        def clone():
                                            value_437 = capture0.get()
                                            value_438 = _storage._copy_e18b50ad06c684(value_437, True)
                                            value_439 = _Cell(value_438)
                                            value_440 = capture1.get()
                                            value_441 = _Cell(value_440)
                                            value_442 = capture2.get()
                                            value_443 = _Cell(value_442)
                                            value_444 = capture3.get()
                                            value_445 = _Cell(value_444)
                                            value_446 = capture4.get()
                                            value_447 = _Cell(value_446)
                                            return value_436(value_439, value_441, value_443, value_445, value_447)
                                        return _Function(unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5, invoke, clone, state._function_code(unit_51912b912434.fn____npm_cache_packages_087394cbb9aede56c3_ba123498a5), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_448 = _roots.keep(value_436(value_427, value_429, value_431, value_433, value_435))
                                    value_449 = _Cell(value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_421, value_422, value_423, value_424, value_425, value_449)
                                    _stmt_stack[-1].append(value_450)
                                    value_451 = _Cell(value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = _roots.keep(_Vector([value_451], 1))
                                    local_t2p_l1584_dc044e874b_452 = _roots.bind(_Cell(value_452))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_454 = _roots.keep(local_t2p_l1584_dc044e874b_452)
                                value_455 = value_454
                            value_456 = _Cell(value_455)
                            _stmt_stack[-1].append(value_456)
                            value_457 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_416, value_418, value_420, value_456)
                            _stmt_stack[-1].append(value_457)
                            value_458 = value_457
                        local_t2p_l1585_321631bf4c_458 = value_458
                        _roots.scopes[-1].append(local_t2p_l1585_321631bf4c_458)
                    _stmt_stack.append([])
                    try:
                        value_460 = local_t2p_l1585_321631bf4c_458
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = "catch"
                        value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_462,))
                        _stmt_stack[-1].append(value_463)
                        value_464 = _Cell(value_463)
                        _stmt_stack[-1].append(value_464)
                        value_465 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_461, value_464)
                        _stmt_stack[-1].append(value_465)
                        local_t2p_l1586_768e866e13_465 = value_465
                        _roots.scopes[-1].append(local_t2p_l1586_768e866e13_465)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_467 = local_t2p_l1585_321631bf4c_458
                        value_468 = _Cell(value_467)
                        _stmt_stack[-1].append(value_468)
                        value_469 = local_t2p_l1586_768e866e13_465
                        value_470 = _Cell(value_469)
                        _stmt_stack[-1].append(value_470)
                        value_471 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_468, value_470)
                        _stmt_stack[-1].append(value_471)
                        local_t2p_l1587_003c71ccc2_471 = value_471
                        _roots.scopes[-1].append(local_t2p_l1587_003c71ccc2_471)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_473 = local_t2p_l1587_003c71ccc2_471
                    value_474 = _Cell(value_473)
                    _stmt_stack[-1].append(value_474)
                    value_475 = local_t2p_l1585_321631bf4c_458
                    value_476 = _Cell(value_475)
                    _stmt_stack[-1].append(value_476)
                    value_477 = local_t2p_l1586_768e866e13_465
                    value_478 = _Cell(value_477)
                    _stmt_stack[-1].append(value_478)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_479 = _Cell("")
                            _stmt_stack[-1].append(value_479)
                            value_480 = _Cell(1.0)
                            _stmt_stack[-1].append(value_480)
                            value_481 = _Cell("")
                            _stmt_stack[-1].append(value_481)
                            value_482 = _Cell(False)
                            _stmt_stack[-1].append(value_482)
                            value_483 = _Cell(True)
                            _stmt_stack[-1].append(value_483)
                            value_484 = local_t2p_l1553_65593a3de1_34
                            value_485 = _Cell(value_484)
                            _stmt_stack[-1].append(value_485)
                            def value_486(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_cefad59809(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_487 = capture0.get()
                                    value_488 = _Cell(value_487)
                                    return value_486(value_488)
                                return _Function(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_cefad59809, invoke, clone, state._function_code(unit_8b118f05f99e.fn____npm_cache_packages_087394cbb9aede56c3_cefad59809), (state, capture0,))
                            value_489 = _roots.keep(value_486(value_485))
                            value_490 = _Cell(value_489)
                            _stmt_stack[-1].append(value_490)
                            value_491 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_479, value_480, value_481, value_482, value_483, value_490)
                            _stmt_stack[-1].append(value_491)
                            value_492 = _Cell(value_491)
                            _stmt_stack[-1].append(value_492)
                            value_493 = _roots.keep(_Vector([value_492], 1))
                            local_t2p_l1588_00f54d98b5_493 = _roots.bind(_Cell(value_493))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_495 = _roots.keep(local_t2p_l1588_00f54d98b5_493)
                        value_496 = value_495
                    value_497 = _Cell(value_496)
                    _stmt_stack[-1].append(value_497)
                    value_498 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_474, value_476, value_478, value_497)
                    _stmt_stack[-1].append(value_498)
                    value_499 = value_498
                _roots.operands[0].append(value_499)
                return value_499
            try:
                value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_500)
                return value_500
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_087394cbb9aede56c3_7502483e70 = False
def fn____npm_cache_packages_087394cbb9aede56c3_7502483e70(state, local_t2p_l1755_fd2098fd46_0, local_t2p_l1756_25fbec2ec3_1, local_t2p_l1757_1d9acc1885_2, local_t2p_l1758_fe53652931_3, local_t2p_l1759_d77ab98d2b_4, local_t2p_l1760_a56754c5c5_5):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_7502483e70"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_7502483e70, unit_856f53a0b353, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_7502483e70:
        from pcc_npm_zustand.units.esm.middleware_67fc01ce6f.functions import part_a as unit_856f53a0b353
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_7502483e70 = True
    with state._heap.frame(state, (local_t2p_l1755_fd2098fd46_0, local_t2p_l1756_25fbec2ec3_1, local_t2p_l1757_1d9acc1885_2, local_t2p_l1758_fe53652931_3, local_t2p_l1759_d77ab98d2b_4, local_t2p_l1760_a56754c5c5_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1755_fd2098fd46_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1756_25fbec2ec3_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1760_a56754c5c5_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1757_1d9acc1885_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1758_fe53652931_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1760_a56754c5c5_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l1760_a56754c5c5_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1760_a56754c5c5_5.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(2.0)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_856f53a0b353.fn____npm_cache_packages_087394cbb9aede56c3_d725444271(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26, value_31)
                _stmt_stack[-1].append(value_32)
                _roots.operands[0].append(value_32)
                return value_32
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_5aff054e5d = False
def fn____npm_cache_packages_087394cbb9aede56c3_5aff054e5d(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_5aff054e5d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_5aff054e5d, unit_cd8f1bf3f4c0
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_5aff054e5d:
        from pcc_npm_zustand.units.esm import middleware_67fc01ce6f as unit_cd8f1bf3f4c0
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_5aff054e5d = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_087394cbb9aede56c3_84adbe6124.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_087394cbb9aede56c3_665a11052d = False
def fn____npm_cache_packages_087394cbb9aede56c3_665a11052d(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_665a11052d"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_665a11052d, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_665a11052d:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_665a11052d = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("devtools")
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

_linked_fn____npm_cache_packages_087394cbb9aede56c3_1c00a9bf3c = False
def fn____npm_cache_packages_087394cbb9aede56c3_1c00a9bf3c(state):
    "Generated function: fn____npm_cache_packages_087394cbb9aede56c3_1c00a9bf3c"
    global _linked_fn____npm_cache_packages_087394cbb9aede56c3_1c00a9bf3c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_087394cbb9aede56c3_1c00a9bf3c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_087394cbb9aede56c3_1c00a9bf3c = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("oldImpl")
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
