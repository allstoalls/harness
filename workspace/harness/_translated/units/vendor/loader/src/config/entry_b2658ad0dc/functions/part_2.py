# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893 = False
def fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893(state, local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4):
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_fn_da73f64893 = True
    with state._heap.frame(state, (local_t2p_l68_7c1e8a52bd_0, local_t2p_l69_b7c6e616fa_1, local_t2p_l70_df915044d4_2, local_t2p_l71_410ee583b3_3, local_t2p_l72_8a8b358134_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l71_410ee583b3_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l73_0c46b7f83c_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l74_dfd2936577_9 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_11 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_13 = local_t2p_l73_0c46b7f83c_8.get()
                                    _stmt_stack[-1].append(value_13)
                                    value_14 = _Cell(value_13)
                                    _stmt_stack[-1].append(value_14)
                                    value_15 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_15)
                                    value_16 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_14, value_15)
                                    _stmt_stack[-1].append(value_16)
                                    local_t2p_l74_dfd2936577_9.value = value_16
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_12:
                                if value_12.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l75_8904cfc5f1_16 = _roots.bind(_Cell(value_12.value))
                                        with _roots.heap.statement_context:
                                            value_18 = None
                                            try:
                                                try:
                                                    def value_20():
                                                        with _roots.heap.statement_context:
                                                            value_21 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_23 = local_t2p_l73_0c46b7f83c_8.get()
                                                                        _stmt_stack[-1].append(value_23)
                                                                        value_24 = _Cell(value_23)
                                                                        _stmt_stack[-1].append(value_24)
                                                                        value_25 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_24)
                                                                except _Thrown as value_22:
                                                                    if value_22.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l76_7abea40ec6_25 = _roots.bind(_Cell(value_22.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_22:
                                                                value_21 = value_22
                                                            if not isinstance(value_21, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_21):
                                                                        pass
                                                                except BaseException as value_22:
                                                                    value_21 = value_22
                                                            if value_21 is not None:
                                                                raise value_21
                                                    value_20()
                                                except _Thrown as value_19:
                                                    if value_19.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l77_93acd82ba8_26 = _roots.bind(_Cell(value_19.value))
                                                    else:
                                                        raise
                                            except BaseException as value_19:
                                                value_18 = value_19
                                            if not isinstance(value_18, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_18):
                                                        pass
                                                except BaseException as value_19:
                                                    value_18 = value_19
                                            if value_18 is not None:
                                                raise value_18
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l75_8904cfc5f1_16.get()
                                            _stmt_stack[-1].append(value_28)
                                            raise _Thrown("_exception_e18b50ad06c684", value_28, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_12:
                            value_11 = value_12
                        if not isinstance(value_11, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_11):
                                    pass
                            except BaseException as value_12:
                                value_11 = value_12
                        if value_11 is not None:
                            raise value_11
                    value_29 = local_t2p_l74_dfd2936577_9.get()
                    _stmt_stack[-1].append(value_29)
                    value_30 = value_29
                local_t2p_l78_74f2c69a00_30 = value_30
                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_30)
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l73_0c46b7f83c_8.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(1.0)
                _stmt_stack[-1].append(value_34)
                value_35 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_33, value_34)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l72_8a8b358134_4.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_37)
                _stmt_stack[-1].append(value_38)
                local_t2p_l79_e582939d8a_38 = _roots.bind(_Cell(value_38))
            except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l80_57d75c6e32_39 = _roots.bind(_Cell(None, False))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_41 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l79_e582939d8a_38.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_45)
                                    value_46 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_44, value_45)
                                    _stmt_stack[-1].append(value_46)
                                    local_t2p_l80_57d75c6e32_39.value = value_46
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Thrown as value_42:
                                if value_42.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l81_ac80d6242e_46 = _roots.bind(_Cell(value_42.value))
                                        with _roots.heap.statement_context:
                                            value_48 = None
                                            try:
                                                try:
                                                    def value_50():
                                                        with _roots.heap.statement_context:
                                                            value_51 = None
                                                            try:
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_53 = local_t2p_l79_e582939d8a_38.get()
                                                                        _stmt_stack[-1].append(value_53)
                                                                        value_54 = _Cell(value_53)
                                                                        _stmt_stack[-1].append(value_54)
                                                                        value_55 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_54)
                                                                except _Thrown as value_52:
                                                                    if value_52.type_key == "_exception_e18b50ad06c684":
                                                                        with _roots.heap.scope_context:
                                                                            local_t2p_l82_620cd159b2_55 = _roots.bind(_Cell(value_52.value))
                                                                    else:
                                                                        raise
                                                            except BaseException as value_52:
                                                                value_51 = value_52
                                                            if not isinstance(value_51, (_Exit, _Abort)):
                                                                try:
                                                                    with _Unwinding(state, value_51):
                                                                        pass
                                                                except BaseException as value_52:
                                                                    value_51 = value_52
                                                            if value_51 is not None:
                                                                raise value_51
                                                    value_50()
                                                except _Thrown as value_49:
                                                    if value_49.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l83_8862fa430a_56 = _roots.bind(_Cell(value_49.value))
                                                    else:
                                                        raise
                                            except BaseException as value_49:
                                                value_48 = value_49
                                            if not isinstance(value_48, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_48):
                                                        pass
                                                except BaseException as value_49:
                                                    value_48 = value_49
                                            if value_48 is not None:
                                                raise value_48
                                        _stmt_stack.append([])
                                        try:
                                            value_58 = local_t2p_l81_ac80d6242e_46.get()
                                            _stmt_stack[-1].append(value_58)
                                            raise _Thrown("_exception_e18b50ad06c684", value_58, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_42:
                            value_41 = value_42
                        if not isinstance(value_41, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_41):
                                    pass
                            except BaseException as value_42:
                                value_41 = value_42
                        if value_41 is not None:
                            raise value_41
                    value_59 = local_t2p_l80_57d75c6e32_39.get()
                    _stmt_stack[-1].append(value_59)
                    value_60 = value_59
                local_t2p_l84_b80febd6a6_60 = value_60
                _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_60)
            _stmt_stack.append([])
            try:
                value_62 = local_t2p_l79_e582939d8a_38.get()
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(1.0)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_63, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_66 = local_t2p_l78_74f2c69a00_30
                        local_t2p_l85_d19e62c43f_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_66)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_68 = local_t2p_l85_d19e62c43f_66
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = "localeCompare"
                        value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                        _stmt_stack[-1].append(value_71)
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_69, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l86_e42fdd540d_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_75 = local_t2p_l85_d19e62c43f_66
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l86_e42fdd540d_73
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_76, value_78)
                        _stmt_stack[-1].append(value_79)
                        local_t2p_l87_b8501ed3b0_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_79)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_81 = local_t2p_l87_b8501ed3b0_79
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = local_t2p_l85_d19e62c43f_66
                    value_84 = _Cell(value_83)
                    _stmt_stack[-1].append(value_84)
                    value_85 = local_t2p_l86_e42fdd540d_73
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    with _roots.heap.scope_context:
                        try:
                            value_87 = local_t2p_l84_b80febd6a6_60
                            value_88 = _Cell(value_87)
                            value_89 = _Vector([value_88], 1)
                            local_t2p_l88_53a4f681e3_89 = _roots.bind(_Cell(value_89))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_91 = _roots.keep(local_t2p_l88_53a4f681e3_89)
                        value_92 = value_91
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_82, value_84, value_86, value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = value_94
                raise _Return(value_95)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce(state, local_t2p_l239_4a1fc9c484_0, local_t2p_l240_b2de68daa3_1, local_t2p_l241_ea025e53d8_2, local_t2p_l242_b6edf2537f_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f2de9e85d636, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce = True
    with state._heap.frame(state, (local_t2p_l239_4a1fc9c484_0, local_t2p_l240_b2de68daa3_1, local_t2p_l241_ea025e53d8_2, local_t2p_l242_b6edf2537f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l242_b6edf2537f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = local_t2p_l242_b6edf2537f_3.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = _Cell(value_9)
                                _stmt_stack[-1].append(value_10)
                                value_11 = _Cell("fiber")
                                _stmt_stack[-1].append(value_11)
                                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                                _stmt_stack[-1].append(value_12)
                                local_t2p_l243_ca8ea9adc4_12 = value_12
                                _roots.scopes[-1].append(local_t2p_l243_ca8ea9adc4_12)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_14 = local_t2p_l243_ca8ea9adc4_12
                            value_15 = value_14.tag
                            value_16 = value_15 == 0
                            value_17 = value_16
                            if not value_16:
                                value_18 = local_t2p_l243_ca8ea9adc4_12
                                value_19 = value_18.tag
                                value_20 = value_19 == 1
                                value_17 = value_20
                            if value_17:
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_22)
                                value_21 = value_22
                            else:
                                value_23 = local_t2p_l243_ca8ea9adc4_12
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _Cell("uid")
                                _stmt_stack[-1].append(value_25)
                                value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                                _stmt_stack[-1].append(value_26)
                                value_21 = value_26
                            value_27 = _roots.keep(value_21)
                        local_t2p_l244_a1c0e986e2_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l244_a1c0e986e2_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = local_t2p_l244_a1c0e986e2_27
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_30)
                    if value_31:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_33 = local_t2p_l240_b2de68daa3_1.get()
                                        _stmt_stack[-1].append(value_33)
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_34)
                                        _stmt_stack[-1].append(value_35)
                                        local_t2p_l245_2dbae27358_35 = value_35
                                        _roots.scopes[-1].append(local_t2p_l245_2dbae27358_35)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_37 = local_t2p_l245_2dbae27358_35
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = "includes"
                                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                        _stmt_stack[-1].append(value_40)
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                        _stmt_stack[-1].append(value_42)
                                        local_t2p_l246_0cb76d6b74_42 = value_42
                                        _roots.scopes[-1].append(local_t2p_l246_0cb76d6b74_42)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_44 = local_t2p_l245_2dbae27358_35
                                        value_45 = _Cell(value_44)
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = local_t2p_l246_0cb76d6b74_42
                                        value_47 = _Cell(value_46)
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                        _stmt_stack[-1].append(value_48)
                                        local_t2p_l247_8ba40fafca_48 = value_48
                                        _roots.scopes[-1].append(local_t2p_l247_8ba40fafca_48)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_50 = local_t2p_l247_8ba40fafca_48
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    value_52 = local_t2p_l245_2dbae27358_35
                                    value_53 = _Cell(value_52)
                                    _stmt_stack[-1].append(value_53)
                                    value_54 = local_t2p_l246_0cb76d6b74_42
                                    value_55 = _Cell(value_54)
                                    _stmt_stack[-1].append(value_55)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_56 = "config"
                                            value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_56,))
                                            value_58 = _Cell(value_57)
                                            value_59 = _Vector([value_58], 1)
                                            local_t2p_l248_babe08786a_59 = _roots.bind(_Cell(value_59))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_61 = _roots.keep(local_t2p_l248_babe08786a_59)
                                        value_62 = value_61
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = value_64
                                local_t2p_l249_fdaedc4341_65 = value_65
                                _roots.scopes[-1].append(local_t2p_l249_fdaedc4341_65)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_67 = local_t2p_l249_fdaedc4341_65
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_68)
                            if value_69:
                                value_71 = local_t2p_l249_fdaedc4341_65
                                value_70 = value_71
                            else:
                                value_72 = local_t2p_l242_b6edf2537f_3.get()
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("options")
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell(value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell("group")
                                _stmt_stack[-1].append(value_79)
                                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_78, value_79)
                                _stmt_stack[-1].append(value_80)
                                value_70 = value_80
                            value_81 = _roots.keep(value_70)
                        value_32 = value_81
                    else:
                        value_82 = local_t2p_l244_a1c0e986e2_27
                        value_32 = value_82
                    value_83 = _roots.keep(value_32)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_6, value_84)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_86 = local_t2p_l242_b6edf2537f_3.get()
                _stmt_stack[-1].append(value_86)
                value_87 = _Cell(value_86)
                _stmt_stack[-1].append(value_87)
                value_88 = local_t2p_l239_4a1fc9c484_0.get()
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = local_t2p_l240_b2de68daa3_1.get()
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = local_t2p_l241_ea025e53d8_2.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                def value_94(capture0, capture1, capture2):
                    def invoke(argument3):
                        return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_95 = capture0.get()
                        value_96 = _storage._copy_e18b50ad06c684(value_95, True)
                        value_97 = _Cell(value_96)
                        value_98 = capture1.get()
                        value_99 = _Cell(value_98)
                        value_100 = capture2.get()
                        value_101 = _Cell(value_100)
                        return value_94(value_97, value_99, value_101)
                    return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_97858d6e8a), (state, capture0, capture1, capture2,))
                value_102 = _roots.keep(value_94(value_89, value_91, value_93))
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_87, value_103)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f(state, local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1, local_t2p_l252_8ef0626be3_2, local_t2p_l253_976a7ba71d_3) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f770a2af8f = True
    with state._heap.frame(state, (local_t2p_l250_56655f14ae_0, local_t2p_l251_ee109d0e5e_1, local_t2p_l252_8ef0626be3_2, local_t2p_l253_976a7ba71d_3,)) as _roots:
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
                        local_t2p_l254_9eb1c5a67d_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l254_9eb1c5a67d_7)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l254_9eb1c5a67d_7
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "setPrototypeOf"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_10, value_13)
                        _stmt_stack[-1].append(value_14)
                        local_t2p_l255_f3b5395029_14 = value_14
                        _roots.scopes[-1].append(local_t2p_l255_f3b5395029_14)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_16 = local_t2p_l254_9eb1c5a67d_7
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = local_t2p_l255_f3b5395029_14
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_17, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l256_f6bd75e590_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l256_f6bd75e590_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = local_t2p_l256_f6bd75e590_20
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l254_9eb1c5a67d_7
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l255_f3b5395029_14
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l253_976a7ba71d_3.get()
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("ctx")
                            _stmt_stack[-1].append(value_32)
                            value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l253_976a7ba71d_3.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell("parent")
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell("ctx")
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _roots.keep(_Vector([value_34, value_44], 2))
                            local_t2p_l257_5f50f1db47_45 = _roots.bind(_Cell(value_45))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_47 = _roots.keep(local_t2p_l257_5f50f1db47_45)
                        value_48 = value_47
                    value_49 = _Cell(value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_23, value_25, value_27, value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = value_50
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l253_976a7ba71d_3.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l250_56655f14ae_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = local_t2p_l251_ee109d0e5e_1.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = local_t2p_l252_8ef0626be3_2.get()
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                def value_60(capture0, capture1, capture2):
                    def invoke(argument3):
                        return fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce(state, capture0, capture1, capture2, _Cell(argument3))
                    def clone():
                        value_61 = capture0.get()
                        value_62 = _storage._copy_e18b50ad06c684(value_61, True)
                        value_63 = _Cell(value_62)
                        value_64 = capture1.get()
                        value_65 = _Cell(value_64)
                        value_66 = capture2.get()
                        value_67 = _Cell(value_66)
                        return value_60(value_63, value_65, value_67)
                    return _Function(fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce, invoke, clone, state._function_code(fn_vendor_loader_src_config_entry_ts_t2p_as_f6c5d9d2ce), (state, capture0, capture1, capture2,))
                value_68 = _roots.keep(value_60(value_55, value_57, value_59))
                value_69 = _Cell(value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_69)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d03996f734 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_d03996f734(state, local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_d03996f734"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d03996f734, unit_978244ecfe9e, unit_a28d0c353178, unit_de9cf03b56cf, unit_f2de9e85d636
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d03996f734:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_c as unit_f2de9e85d636
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_d03996f734 = True
    with state._heap.frame(state, (local_t2p_l298_485020c907_0, local_t2p_l299_75376850f1_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l299_75376850f1_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_6)
                if value_7:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l299_75376850f1_1.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = local_t2p_l298_485020c907_0.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        def value_12(capture0):
                            def invoke(argument1):
                                return unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8(state, capture0, _Cell(argument1))
                            def clone():
                                value_13 = capture0.get()
                                value_14 = _Cell(value_13)
                                return value_12(value_14)
                            return _Function(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8, invoke, clone, state._function_code(unit_f2de9e85d636.fn_vendor_loader_src_config_entry_ts_t2p_as_937c85cdd8), (state, capture0,))
                        value_15 = _roots.keep(value_12(value_11))
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_9, value_16)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l299_75376850f1_1.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l298_485020c907_0.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        def value_22(capture0):
                            def invoke(argument1):
                                return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_fd5f9b6e73(state, capture0, _Cell(argument1))
                            def clone():
                                value_23 = capture0.get()
                                value_24 = _Cell(value_23)
                                return value_22(value_24)
                            return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_fd5f9b6e73, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_fd5f9b6e73), (state, capture0,))
                        value_25 = _roots.keep(value_22(value_21))
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_19, value_26)
                    except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f73e6ea471 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_f73e6ea471(state, local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_f73e6ea471"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f73e6ea471, unit_8f2114b967b5, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f73e6ea471:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_3 as unit_8f2114b967b5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_f73e6ea471 = True
    with state._heap.frame(state, (local_t2p_l338_73e917c1d2_0, local_t2p_l339_697156627f_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l339_697156627f_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("pending_5616")
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l339_697156627f_1.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_4, value_5, value_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l339_697156627f_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l338_73e917c1d2_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15(capture0):
                    def invoke(argument1):
                        return unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5(state, capture0, _Cell(argument1))
                    def clone():
                        value_16 = capture0.get()
                        value_17 = _Cell(value_16)
                        return value_15(value_17)
                    return _Function(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5, invoke, clone, state._function_code(unit_8f2114b967b5.fn_vendor_loader_src_config_entry_ts_t2p_as_5c2b1cf2d5), (state, capture0,))
                value_18 = _roots.keep(value_15(value_14))
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_12, value_19)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21e1731aa8 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_21e1731aa8(state, local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_21e1731aa8"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21e1731aa8, unit_4510969f2f81, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21e1731aa8:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_21e1731aa8 = True
    with state._heap.frame(state, (local_t2p_l406_d8306e591d_0, local_t2p_l407_abe4c55afc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l407_abe4c55afc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l406_d8306e591d_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_8834deb2ac(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_8834deb2ac, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_8834deb2ac), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_52c1c1b201 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_52c1c1b201(state, local_t2p_l410_988862de5b_0, local_t2p_l411_d1da75cbbd_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_52c1c1b201"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_52c1c1b201, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_52c1c1b201:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_52c1c1b201 = True
    with state._heap.frame(state, (local_t2p_l410_988862de5b_0, local_t2p_l411_d1da75cbbd_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l411_d1da75cbbd_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l411_d1da75cbbd_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("fiber")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l412_d6f2a82f83_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l412_d6f2a82f83_10
                    value_13 = value_12.tag
                    value_14 = value_13 == 0
                    value_15 = value_14
                    if not value_14:
                        value_16 = local_t2p_l412_d6f2a82f83_10
                        value_17 = value_16.tag
                        value_18 = value_17 == 1
                        value_15 = value_18
                    if value_15:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_20)
                        value_19 = value_20
                    else:
                        value_21 = local_t2p_l412_d6f2a82f83_10
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell("uid")
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_19 = value_24
                    value_25 = _roots.keep(value_19)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = local_t2p_l411_d1da75cbbd_1.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = local_t2p_l410_988862de5b_0.get()
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                def value_32(capture0):
                    def invoke(argument1):
                        return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_a34b656e4e(state, capture0, _Cell(argument1))
                    def clone():
                        value_33 = capture0.get()
                        value_34 = _Cell(value_33)
                        return value_32(value_34)
                    return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_a34b656e4e, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_a34b656e4e), (state, capture0,))
                value_35 = _roots.keep(value_32(value_31))
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_29, value_36)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d886c6f51 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_2d886c6f51(state, local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_2d886c6f51"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d886c6f51, unit_2ba5cc3acfc5, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d886c6f51:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_1 as unit_2ba5cc3acfc5
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_2d886c6f51 = True
    with state._heap.frame(state, (local_t2p_l417_d86c330bbb_0, local_t2p_l418_86f5d81ddc_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l418_86f5d81ddc_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l418_86f5d81ddc_1.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("fiber")
                        _stmt_stack[-1].append(value_9)
                        value_10 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_8, value_9)
                        _stmt_stack[-1].append(value_10)
                        local_t2p_l419_2e543eb58d_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l419_2e543eb58d_10)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_12 = local_t2p_l419_2e543eb58d_10
                    value_13 = value_12.tag
                    value_14 = value_13 == 0
                    value_15 = value_14
                    if not value_14:
                        value_16 = local_t2p_l419_2e543eb58d_10
                        value_17 = value_16.tag
                        value_18 = value_17 == 1
                        value_15 = value_18
                    if value_15:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_20)
                        value_19 = value_20
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_21 = local_t2p_l419_2e543eb58d_10
                                local_t2p_l420_2323411c5e_21 = value_21
                                _roots.scopes[-1].append(local_t2p_l420_2323411c5e_21)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_23 = local_t2p_l420_2323411c5e_21
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = "dispose"
                                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                                _stmt_stack[-1].append(value_28)
                                local_t2p_l421_8683cd7679_28 = value_28
                                _roots.scopes[-1].append(local_t2p_l421_8683cd7679_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_30 = local_t2p_l420_2323411c5e_21
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = local_t2p_l421_8683cd7679_28
                                value_33 = _Cell(value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                                _stmt_stack[-1].append(value_34)
                                local_t2p_l422_e0d8907585_34 = value_34
                                _roots.scopes[-1].append(local_t2p_l422_e0d8907585_34)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_36 = local_t2p_l422_e0d8907585_34
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = local_t2p_l420_2323411c5e_21
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = local_t2p_l421_8683cd7679_28
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = _Vector([], 0)
                                    local_t2p_l423_fc274b76e1_42 = _roots.bind(_Cell(value_42))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_44 = _roots.keep(local_t2p_l423_fc274b76e1_42)
                                value_45 = value_44
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = value_47
                        value_19 = value_48
                    value_49 = _roots.keep(value_19)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_4, value_50)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_52 = local_t2p_l418_86f5d81ddc_1.get()
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = local_t2p_l417_d86c330bbb_0.get()
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                def value_56(capture0):
                    def invoke(argument1):
                        return unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_462b8c9ca7(state, capture0, _Cell(argument1))
                    def clone():
                        value_57 = capture0.get()
                        value_58 = _Cell(value_57)
                        return value_56(value_58)
                    return _Function(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_462b8c9ca7, invoke, clone, state._function_code(unit_2ba5cc3acfc5.fn_vendor_loader_src_config_entry_ts_t2p_as_462b8c9ca7), (state, capture0,))
                value_59 = _roots.keep(value_56(value_55))
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_53, value_60)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05e1632f64 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_05e1632f64(state, local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_05e1632f64"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05e1632f64, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05e1632f64:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_05e1632f64 = True
    with state._heap.frame(state, (local_t2p_l722_eadf510c11_0, local_t2p_l723_b1605f31d7_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l723_b1605f31d7_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79(state, local_t2p_l795_04ea3e215e_0, local_t2p_l796_5bc983b448_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79, unit_4510969f2f81, unit_a28d0c353178
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_6 as unit_4510969f2f81
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_b34fcb8c79 = True
    with state._heap.frame(state, (local_t2p_l795_04ea3e215e_0, local_t2p_l796_5bc983b448_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l796_5bc983b448_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l795_04ea3e215e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_156b3fc83c(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_156b3fc83c, invoke, clone, state._function_code(unit_4510969f2f81.fn_vendor_loader_src_config_entry_ts_t2p_as_156b3fc83c), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1(state, local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1, unit_5050791fda55, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1:
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_4 as unit_5050791fda55
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_cb4f42c2a1 = True
    with state._heap.frame(state, (local_t2p_l818_9c61db4393_0, local_t2p_l819_ac1b72ef0e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_3 = local_t2p_l819_ac1b72ef0e_1.get()
                        _stmt_stack[-1].append(value_3)
                        value_4 = _Cell(value_3)
                        _stmt_stack[-1].append(value_4)
                        value_5 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_4)
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("loader")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l820_155c17c366_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l820_155c17c366_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l820_155c17c366_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "showLog"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l821_1fd1a58e33_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l821_1fd1a58e33_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l820_155c17c366_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l821_1fd1a58e33_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l822_2e65f76d5d_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l822_2e65f76d5d_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l822_2e65f76d5d_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l820_155c17c366_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l821_1fd1a58e33_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = local_t2p_l819_ac1b72ef0e_1.get()
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReceiver_4778____5b296403d9(state, value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell(value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = "apply"
                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _roots.keep(_Vector([value_32, value_35], 2))
                            local_t2p_l823_f61a35aebc_36 = _roots.bind(_Cell(value_36))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_38 = _roots.keep(local_t2p_l823_f61a35aebc_36)
                        value_39 = value_38
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_24, value_26, value_28, value_40)
                    _stmt_stack[-1].append(value_41)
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
            _stmt_stack.append([])
            try:
                value_43 = local_t2p_l819_ac1b72ef0e_1.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l818_9c61db4393_0.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0):
                    def invoke(argument1):
                        return unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_46fb85a6ba(state, capture0, _Cell(argument1))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        return value_47(value_49)
                    return _Function(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_46fb85a6ba, invoke, clone, state._function_code(unit_5050791fda55.fn_vendor_loader_src_config_entry_ts_t2p_as_46fb85a6ba), (state, capture0,))
                value_50 = _roots.keep(value_47(value_46))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_44, value_51)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7ad8540142 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_7ad8540142(state, local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_7ad8540142"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7ad8540142, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7ad8540142:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_7ad8540142 = True
    with state._heap.frame(state, (local_t2p_l843_fa5e63dcb0_0, local_t2p_l844_629c53ca5e_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l844_629c53ca5e_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReturn_13797____5118ba0995(state, value_4, value_6)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746 = False
def fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746(state, local_t2p_l851_e0ba5d4a20_0, local_t2p_l852_424eb2d74c_1) -> None:
    "Generated function: fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746"
    global _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746, unit_a28d0c353178, unit_de9cf03b56cf
    if not _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.vendor.loader.src.config.entry_b2658ad0dc.functions import part_d as unit_de9cf03b56cf
        _linked_fn_vendor_loader_src_config_entry_ts_t2p_as_e1547f9746 = True
    with state._heap.frame(state, (local_t2p_l851_e0ba5d4a20_0, local_t2p_l852_424eb2d74c_1,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_3 = local_t2p_l852_424eb2d74c_1.get()
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(value_3)
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l851_e0ba5d4a20_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                def value_7(capture0):
                    def invoke(argument1):
                        return unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_6306cf67b9(state, capture0, _Cell(argument1))
                    def clone():
                        value_8 = capture0.get()
                        value_9 = _Cell(value_8)
                        return value_7(value_9)
                    return _Function(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_6306cf67b9, invoke, clone, state._function_code(unit_de9cf03b56cf.fn_vendor_loader_src_config_entry_ts_t2p_as_6306cf67b9), (state, capture0,))
                value_10 = _roots.keep(value_7(value_6))
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_4, value_11)
            except (_Return, _Thrown) as _stmt_error:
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
