# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_src_client_index_t_4e4b58945b = False
def fn_packages_client_store_src_client_index_t_4e4b58945b(state, local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4):
    "Generated function: fn_packages_client_store_src_client_index_t_4e4b58945b"
    global _linked_fn_packages_client_store_src_client_index_t_4e4b58945b, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_src_client_index_t_4e4b58945b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_src_client_index_t_4e4b58945b = True
    with state._heap.frame(state, (local_t2p_l86_e42fdd540d_0, local_t2p_l87_b8501ed3b0_1, local_t2p_l88_53a4f681e3_2, local_t2p_l89_8ab40717a2_3, local_t2p_l90_7eadb0def4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l89_8ab40717a2_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("size")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l90_7eadb0def4_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("size")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGet_38692____f134b48610(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_10, value_15)
                value_17 = not (value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = False
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        raise _Return(value_23)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_24 = local_t2p_l89_8ab40717a2_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfStart_273891____b34e40c83c(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l91_73f9084c56_26 = _roots.bind(_Cell(value_26))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l91_73f9084c56_26.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(0.0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_29, value_30)
                        local_t2p_l92_887e886a3b_31 = value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_33 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_35 = local_t2p_l92_887e886a3b_31
                                            value_36 = value_35 >= 0.0
                                            value_37 = value_36
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_37:
                                            break
                                        try:
                                            def value_38():
                                                nonlocal local_t2p_l92_887e886a3b_31
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l91_73f9084c56_26.get()
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = _Cell(value_39)
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = local_t2p_l92_887e886a3b_31
                                                        value_42 = _Cell(value_41)
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfAt_278732____27628b1a67(state, value_40, value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        local_t2p_l93_bae8f70828_43 = value_43
                                                        _roots.scopes[-1].append(local_t2p_l93_bae8f70828_43)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_45 = local_t2p_l90_7eadb0def4_4.get()
                                                                local_t2p_l94_457d2acd90_45 = value_45
                                                                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_45)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_47 = local_t2p_l94_457d2acd90_45
                                                                value_48 = _Cell(value_47)
                                                                _stmt_stack[-1].append(value_48)
                                                                value_49 = "has"
                                                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_49,))
                                                                _stmt_stack[-1].append(value_50)
                                                                value_51 = _Cell(value_50)
                                                                _stmt_stack[-1].append(value_51)
                                                                value_52 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_48, value_51)
                                                                _stmt_stack[-1].append(value_52)
                                                                local_t2p_l95_83189293b8_52 = value_52
                                                                _roots.scopes[-1].append(local_t2p_l95_83189293b8_52)
                                                            with _roots.heap.statement_context:
                                                                value_54 = local_t2p_l94_457d2acd90_45
                                                                value_55 = _Cell(value_54)
                                                                _stmt_stack[-1].append(value_55)
                                                                value_56 = local_t2p_l95_83189293b8_52
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_55, value_57)
                                                                _stmt_stack[-1].append(value_58)
                                                                local_t2p_l96_15cb31a92e_58 = value_58
                                                                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_58)
                                                            value_60 = local_t2p_l96_15cb31a92e_58
                                                            value_61 = _Cell(value_60)
                                                            _stmt_stack[-1].append(value_61)
                                                            value_62 = local_t2p_l94_457d2acd90_45
                                                            value_63 = _Cell(value_62)
                                                            _stmt_stack[-1].append(value_63)
                                                            value_64 = local_t2p_l95_83189293b8_52
                                                            value_65 = _Cell(value_64)
                                                            _stmt_stack[-1].append(value_65)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_66 = local_t2p_l93_bae8f70828_43
                                                                    value_67 = _Cell(value_66)
                                                                    value_68 = _Vector([value_67], 1)
                                                                    local_t2p_l97_710aa6b62f_68 = _roots.bind(_Cell(value_68))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_70 = _roots.keep(local_t2p_l97_710aa6b62f_68)
                                                                value_71 = value_70
                                                            value_72 = _Cell(value_71)
                                                            _stmt_stack[-1].append(value_72)
                                                            value_73 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_61, value_63, value_65, value_72)
                                                            _stmt_stack[-1].append(value_73)
                                                            value_74 = value_73
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_75)
                                                        value_77 = not (value_76)
                                                        value_78 = value_77
                                                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_78,))
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = _Cell(value_79)
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_80)
                                                        if value_81:
                                                            with _roots.heap.statement_context:
                                                                value_82 = False
                                                                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_82,))
                                                                _stmt_stack[-1].append(value_83)
                                                                raise _Return(value_83)
                                                        else:
                                                            pass
                                            value_38()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_84():
                                                nonlocal local_t2p_l92_887e886a3b_31
                                                _stmt_stack.append([])
                                                try:
                                                    value_85 = local_t2p_l91_73f9084c56_26.get()
                                                    _stmt_stack[-1].append(value_85)
                                                    value_86 = _Cell(value_85)
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = local_t2p_l92_887e886a3b_31
                                                    value_88 = value_87 + 1.0
                                                    value_89 = _Cell(value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_277205____dfbb1ed31d(state, value_86, value_89)
                                                    local_t2p_l92_887e886a3b_31 = value_90
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_84()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_1aae260824799b":
                                    with _roots.heap.scope_context:
                                        local_t2p_l98_fb80d8a83a_90 = _roots.bind(_Cell(value_34.value))
                                        with _roots.heap.statement_context:
                                            value_92 = None
                                            try:
                                                try:
                                                    def value_94():
                                                        nonlocal local_t2p_l92_887e886a3b_31
                                                        with _roots.heap.statement_context:
                                                            value_95 = local_t2p_l91_73f9084c56_26.get()
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = _Cell(value_95)
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_96)
                                                    value_94()
                                                except _Thrown as value_93:
                                                    if value_93.type_key == "_exception_1aae260824799b":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l99_92f082e013_97 = _roots.bind(_Cell(value_93.value))
                                                    else:
                                                        raise
                                            except BaseException as value_93:
                                                value_92 = value_93
                                            if not isinstance(value_92, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_92):
                                                        pass
                                                except BaseException as value_93:
                                                    value_92 = value_93
                                            if value_92 is not None:
                                                raise value_92
                                        _stmt_stack.append([])
                                        try:
                                            value_99 = local_t2p_l98_fb80d8a83a_90.get()
                                            _stmt_stack[-1].append(value_99)
                                            raise _Thrown("_exception_1aae260824799b", value_99, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_34:
                            value_33 = value_34
                        if not isinstance(value_33, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_33):
                                    _stmt_stack.append([])
                                    try:
                                        value_100 = local_t2p_l91_73f9084c56_26.get()
                                        _stmt_stack[-1].append(value_100)
                                        value_101 = _Cell(value_100)
                                        _stmt_stack[-1].append(value_101)
                                        value_102 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfClose_276353____e65a264431(state, value_101)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_34:
                                value_33 = value_34
                        if value_33 is not None:
                            raise value_33
            _stmt_stack.append([])
            try:
                value_103 = True
                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_103,))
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
            _stmt_stack.append([])
            try:
                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_105)
                raise _Return(value_105)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_src_client_index_t_408afc3590 = False
def fn_packages_client_store_src_client_index_t_408afc3590(state, local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4):
    "Generated function: fn_packages_client_store_src_client_index_t_408afc3590"
    global _linked_fn_packages_client_store_src_client_index_t_408afc3590, unit_3d0c4d3b503e, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f27a6b9cd6f7, unit_f3cec2912a92, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_packages_client_store_src_client_index_t_408afc3590:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_c as unit_f3cec2912a92
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_store_src_client_index_t_408afc3590 = True
    with state._heap.frame(state, (local_t2p_l130_57da4bd172_0, local_t2p_l131_8161343142_1, local_t2p_l132_5f21fb8a24_2, local_t2p_l133_93c8fd8dd5_3, local_t2p_l134_a802cd0be7_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("localStorage")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_6, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "undefined"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                        _stmt_stack[-1].append(value_20)
                        raise _Return(value_20)
                    except (_Return, _Thrown) as _stmt_error:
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
            with _roots.heap.statement_context:
                value_21 = None
                try:
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_23 = _Cell("raw")
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(False)
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                                _stmt_stack[-1].append(value_25)
                                local_t2p_l135_096085a258_25 = _roots.bind(_Cell(value_25))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l135_096085a258_25.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_29 = _Cell("localStorage")
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _Cell(True)
                                        _stmt_stack[-1].append(value_30)
                                        value_31 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_29, value_30)
                                        _stmt_stack[-1].append(value_31)
                                        local_t2p_l136_ae846fa7aa_31 = value_31
                                        _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_31)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_33 = local_t2p_l136_ae846fa7aa_31
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = "getItem"
                                        value_36 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_35,))
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(value_36)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_34, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l137_81d478ef98_38 = value_38
                                        _roots.scopes[-1].append(local_t2p_l137_81d478ef98_38)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_40 = local_t2p_l136_ae846fa7aa_31
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = local_t2p_l137_81d478ef98_38
                                        value_43 = _Cell(value_42)
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_41, value_43)
                                        _stmt_stack[-1].append(value_44)
                                        local_t2p_l138_ca7e7b6362_44 = value_44
                                        _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_44)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_46 = local_t2p_l138_ca7e7b6362_44
                                    value_47 = _Cell(value_46)
                                    _stmt_stack[-1].append(value_47)
                                    value_48 = local_t2p_l136_ae846fa7aa_31
                                    value_49 = _Cell(value_48)
                                    _stmt_stack[-1].append(value_49)
                                    value_50 = local_t2p_l137_81d478ef98_38
                                    value_51 = _Cell(value_50)
                                    _stmt_stack[-1].append(value_51)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_52 = local_t2p_l134_a802cd0be7_4.get()
                                            value_53 = _Cell(value_52)
                                            value_54 = _Vector([value_53], 1)
                                            local_t2p_l139_5521bc3a57_54 = _roots.bind(_Cell(value_54))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_56 = _roots.keep(local_t2p_l139_5521bc3a57_54)
                                        value_57 = value_56
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_47, value_49, value_51, value_58)
                                    _stmt_stack[-1].append(value_59)
                                    value_60 = value_59
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_61)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_63 = local_t2p_l135_096085a258_25.get()
                                _stmt_stack[-1].append(value_63)
                                value_64 = _Cell(value_63)
                                _stmt_stack[-1].append(value_64)
                                value_65 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = _Cell(value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_1
                                _stmt_stack[-1].append(value_67)
                                value_68 = _Cell(value_67)
                                _stmt_stack[-1].append(value_68)
                                value_69 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsStrictEqual_113464____e06c6f3cc0(state, value_66, value_68)
                                value_70 = not (value_69)
                                value_71 = value_70
                                value_72 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_71,))
                                _stmt_stack[-1].append(value_72)
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsTruthy_130186____bef2a6bc9a(state, value_73)
                                if value_74:
                                    with _roots.heap.statement_context:
                                        def value_75():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_76 = local_t2p_l133_93c8fd8dd5_3.get()
                                                    local_t2p_l140_e536a2cffc_76 = value_76
                                                    _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_76)
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_78 = local_t2p_l140_e536a2cffc_76
                                                    value_79 = _Cell(value_78)
                                                    _stmt_stack[-1].append(value_79)
                                                    value_80 = "setState"
                                                    value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_80,))
                                                    _stmt_stack[-1].append(value_81)
                                                    value_82 = _Cell(value_81)
                                                    _stmt_stack[-1].append(value_82)
                                                    value_83 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_79, value_82)
                                                    _stmt_stack[-1].append(value_83)
                                                    local_t2p_l141_870182163f_83 = value_83
                                                    _roots.scopes[-1].append(local_t2p_l141_870182163f_83)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_85 = local_t2p_l140_e536a2cffc_76
                                                    value_86 = _Cell(value_85)
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = local_t2p_l141_870182163f_83
                                                    value_88 = _Cell(value_87)
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_86, value_88)
                                                    _stmt_stack[-1].append(value_89)
                                                    local_t2p_l142_7614050236_89 = value_89
                                                    _roots.scopes[-1].append(local_t2p_l142_7614050236_89)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_91 = local_t2p_l142_7614050236_89
                                                value_92 = _Cell(value_91)
                                                _stmt_stack[-1].append(value_92)
                                                value_93 = local_t2p_l140_e536a2cffc_76
                                                value_94 = _Cell(value_93)
                                                _stmt_stack[-1].append(value_94)
                                                value_95 = local_t2p_l141_870182163f_83
                                                value_96 = _Cell(value_95)
                                                _stmt_stack[-1].append(value_96)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_97 = _Cell("packages_client_store_src_client_index_ts:7808")
                                                        _stmt_stack[-1].append(value_97)
                                                        value_98 = _Cell("devFreeze")
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = _Cell("")
                                                        _stmt_stack[-1].append(value_100)
                                                        value_101 = _Cell(True)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = _Cell(True)
                                                        _stmt_stack[-1].append(value_102)
                                                        def value_103():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return fn_packages_client_store_src_client_index_t_650281b855(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_103()
                                                            return _Function(fn_packages_client_store_src_client_index_t_650281b855, invoke, clone, state._function_code(fn_packages_client_store_src_client_index_t_650281b855), (state, ))
                                                        value_104 = _roots.keep(value_103())
                                                        value_105 = _Cell(value_104)
                                                        _stmt_stack[-1].append(value_105)
                                                        value_106 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_97, value_98, value_99, value_100, value_101, value_102, value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(value_106)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                                                        _stmt_stack[-1].append(value_108)
                                                        value_109 = _Cell(value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_110 = _Cell("JSON")
                                                                        _stmt_stack[-1].append(value_110)
                                                                        value_111 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_111)
                                                                        value_112 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_110, value_111)
                                                                        _stmt_stack[-1].append(value_112)
                                                                        local_t2p_l143_6d81c35155_112 = value_112
                                                                        _roots.scopes[-1].append(local_t2p_l143_6d81c35155_112)
                                                                    with _roots.heap.statement_context:
                                                                        value_114 = local_t2p_l143_6d81c35155_112
                                                                        value_115 = _Cell(value_114)
                                                                        _stmt_stack[-1].append(value_115)
                                                                        value_116 = "parse"
                                                                        value_117 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_116,))
                                                                        _stmt_stack[-1].append(value_117)
                                                                        value_118 = _Cell(value_117)
                                                                        _stmt_stack[-1].append(value_118)
                                                                        value_119 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_115, value_118)
                                                                        _stmt_stack[-1].append(value_119)
                                                                        local_t2p_l144_afba9a0f90_119 = value_119
                                                                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_119)
                                                                    with _roots.heap.statement_context:
                                                                        value_121 = local_t2p_l143_6d81c35155_112
                                                                        value_122 = _Cell(value_121)
                                                                        _stmt_stack[-1].append(value_122)
                                                                        value_123 = local_t2p_l144_afba9a0f90_119
                                                                        value_124 = _Cell(value_123)
                                                                        _stmt_stack[-1].append(value_124)
                                                                        value_125 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_122, value_124)
                                                                        _stmt_stack[-1].append(value_125)
                                                                        local_t2p_l145_0cd52f4c23_125 = value_125
                                                                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_125)
                                                                    value_127 = local_t2p_l145_0cd52f4c23_125
                                                                    value_128 = _Cell(value_127)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = local_t2p_l143_6d81c35155_112
                                                                    value_130 = _Cell(value_129)
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = local_t2p_l144_afba9a0f90_119
                                                                    value_132 = _Cell(value_131)
                                                                    _stmt_stack[-1].append(value_132)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_133 = local_t2p_l135_096085a258_25.get()
                                                                            _stmt_stack[-1].append(value_133)
                                                                            value_134 = _Cell(value_133)
                                                                            _stmt_stack[-1].append(value_134)
                                                                            value_135 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_134)
                                                                            _stmt_stack[-1].append(value_135)
                                                                            value_136 = _Cell(value_135)
                                                                            _stmt_stack[-1].append(value_136)
                                                                            value_137 = _roots.keep(_Vector([value_136], 1))
                                                                            local_t2p_l146_e0c98ecf34_137 = _roots.bind(_Cell(value_137))
                                                                        value_139 = _roots.keep(local_t2p_l146_e0c98ecf34_137)
                                                                        value_140 = value_139
                                                                    value_141 = _Cell(value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_128, value_130, value_132, value_141)
                                                                    _stmt_stack[-1].append(value_142)
                                                                    value_143 = value_142
                                                                value_144 = _Cell(value_143)
                                                                _stmt_stack[-1].append(value_144)
                                                                value_145 = _roots.keep(_Vector([value_144], 1))
                                                                local_t2p_l147_f90dc91665_145 = _roots.bind(_Cell(value_145))
                                                            value_147 = _roots.keep(local_t2p_l147_f90dc91665_145)
                                                            value_148 = value_147
                                                        value_149 = _Cell(value_148)
                                                        _stmt_stack[-1].append(value_149)
                                                        value_150 = _Cell("devFreeze")
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = _Cell(True)
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_107, value_109, value_149, value_150, value_151)
                                                        _stmt_stack[-1].append(value_152)
                                                        value_153 = _Cell(value_152)
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = True
                                                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_154,))
                                                        _stmt_stack[-1].append(value_155)
                                                        value_156 = _Cell(value_155)
                                                        _stmt_stack[-1].append(value_156)
                                                        value_157 = _roots.keep(_Vector([value_153, value_156], 2))
                                                        local_t2p_l148_6d4368a803_157 = _roots.bind(_Cell(value_157))
                                                    value_159 = _roots.keep(local_t2p_l148_6d4368a803_157)
                                                    value_160 = value_159
                                                value_161 = _Cell(value_160)
                                                _stmt_stack[-1].append(value_161)
                                                value_162 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_92, value_94, value_96, value_161)
                                                _stmt_stack[-1].append(value_162)
                                                value_163 = value_162
                                            return value_163
                                        value_164 = _roots.keep(value_75())
                                else:
                                    pass
                    except _Thrown as value_22:
                        if value_22.type_key == "_exception_1aae260824799b":
                            with _roots.heap.scope_context:
                                local_t2p_l149_a3697c3e83_164 = _roots.bind(_Cell(value_22.value))
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_166 = _Cell("console")
                                            _stmt_stack[-1].append(value_166)
                                            value_167 = _Cell(True)
                                            _stmt_stack[-1].append(value_167)
                                            value_168 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_166, value_167)
                                            _stmt_stack[-1].append(value_168)
                                            local_t2p_l150_e87f8ce08f_168 = value_168
                                            _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_168)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_170 = local_t2p_l150_e87f8ce08f_168
                                            value_171 = _Cell(value_170)
                                            _stmt_stack[-1].append(value_171)
                                            value_172 = "error"
                                            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_172,))
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = _Cell(value_173)
                                            _stmt_stack[-1].append(value_174)
                                            value_175 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_171, value_174)
                                            _stmt_stack[-1].append(value_175)
                                            local_t2p_l151_9fc4f6207a_175 = value_175
                                            _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_175)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_177 = local_t2p_l150_e87f8ce08f_168
                                            value_178 = _Cell(value_177)
                                            _stmt_stack[-1].append(value_178)
                                            value_179 = local_t2p_l151_9fc4f6207a_175
                                            value_180 = _Cell(value_179)
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_178, value_180)
                                            _stmt_stack[-1].append(value_181)
                                            local_t2p_l152_3241db987f_181 = value_181
                                            _roots.scopes[-1].append(local_t2p_l152_3241db987f_181)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_183 = local_t2p_l152_3241db987f_181
                                        value_184 = _Cell(value_183)
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = local_t2p_l150_e87f8ce08f_168
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = local_t2p_l151_9fc4f6207a_175
                                        value_188 = _Cell(value_187)
                                        _stmt_stack[-1].append(value_188)
                                        def value_189():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_190 = local_t2p_l134_a802cd0be7_4.get()
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = _Cell(value_190)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsToString_132840____0b456c87eb(state, value_191)
                                                    value_193 = value_192 + "' rehydration failed:"
                                                    value_194 = "snapshot store '" + value_193
                                                    value_195 = value_194
                                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_195,))
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = local_t2p_l149_a3697c3e83_164.get()
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _Cell(value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = _roots.keep(_Vector([value_197, value_199], 2))
                                                    local_t2p_l153_32630c5be0_200 = _roots.bind(_Cell(value_200))
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_202 = _roots.keep(local_t2p_l153_32630c5be0_200)
                                                value_203 = value_202
                                            return value_203
                                        value_204 = _roots.keep(value_189())
                                        value_205 = _Cell(value_204)
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_184, value_186, value_188, value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = value_206
                                except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_208 = local_t2p_l133_93c8fd8dd5_3.get()
                        local_t2p_l154_d6377fcd0c_208 = value_208
                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_208)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_210 = local_t2p_l154_d6377fcd0c_208
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = "subscribe"
                        value_213 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_212,))
                        _stmt_stack[-1].append(value_213)
                        value_214 = _Cell(value_213)
                        _stmt_stack[-1].append(value_214)
                        value_215 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_211, value_214)
                        _stmt_stack[-1].append(value_215)
                        local_t2p_l155_a896252f35_215 = value_215
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_215)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_217 = local_t2p_l154_d6377fcd0c_208
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = local_t2p_l155_a896252f35_215
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_218, value_220)
                        _stmt_stack[-1].append(value_221)
                        local_t2p_l156_cfe87aebb9_221 = value_221
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_221)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_223 = local_t2p_l156_cfe87aebb9_221
                    value_224 = _Cell(value_223)
                    _stmt_stack[-1].append(value_224)
                    value_225 = local_t2p_l154_d6377fcd0c_208
                    value_226 = _Cell(value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = local_t2p_l155_a896252f35_215
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_229 = _Cell("")
                            _stmt_stack[-1].append(value_229)
                            value_230 = _Cell(1.0)
                            _stmt_stack[-1].append(value_230)
                            value_231 = _Cell("")
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(False)
                            _stmt_stack[-1].append(value_232)
                            value_233 = _Cell(True)
                            _stmt_stack[-1].append(value_233)
                            value_234 = local_t2p_l134_a802cd0be7_4.get()
                            _stmt_stack[-1].append(value_234)
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            def value_236(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_2da7871677(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_237 = capture0.get()
                                    value_238 = _storage._copy_1aae260824799b(value_237, True)
                                    value_239 = _Cell(value_238)
                                    return value_236(value_239)
                                return _Function(unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_2da7871677, invoke, clone, state._function_code(unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_2da7871677), (state, capture0,))
                            value_240 = _roots.keep(value_236(value_235))
                            value_241 = _Cell(value_240)
                            _stmt_stack[-1].append(value_241)
                            value_242 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsSourceCallable_68539____bda9a50e60(state, value_229, value_230, value_231, value_232, value_233, value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell(value_242)
                            _stmt_stack[-1].append(value_243)
                            value_244 = _roots.keep(_Vector([value_243], 1))
                            local_t2p_l157_50fb04dc1b_244 = _roots.bind(_Cell(value_244))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_246 = _roots.keep(local_t2p_l157_50fb04dc1b_244)
                        value_247 = value_246
                    value_248 = _Cell(value_247)
                    _stmt_stack[-1].append(value_248)
                    value_249 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_224, value_226, value_228, value_248)
                    _stmt_stack[-1].append(value_249)
                    value_250 = value_249
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _stmt_stack[-1].append(value_251)
                raise _Return(value_251)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_src_client_index_t_a420ac66a1 = False
def fn_packages_client_store_src_client_index_t_a420ac66a1(state):
    "Generated function: fn_packages_client_store_src_client_index_t_a420ac66a1"
    global _linked_fn_packages_client_store_src_client_index_t_a420ac66a1, unit_21f844117e8f, unit_3c42c83b68ad, unit_717b37148409
    if not _linked_fn_packages_client_store_src_client_index_t_a420ac66a1:
        from pcc_npm_zustand.units.esm import vanilla_96b7397ded as unit_21f844117e8f
        from pcc_npm_immer.units.dist import immer_5af9cbcc5a as unit_3c42c83b68ad
        from pcc_npm_zustand.units.esm import middleware_2df27b4346 as unit_717b37148409
        _linked_fn_packages_client_store_src_client_index_t_a420ac66a1 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global_______npm_catalog_evidence_20261017_cach_e555a3e404.get()
                value_2 = _Cell(value_1)
                value_3 = state.global_______npm_catalog_evidence_20261017_cach_8cd019a545.get()
                value_4 = _Cell(value_3)
                value_5 = state.global_______npm_catalog_evidence_20261017_cach_e7708c86d2.get()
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

_linked_fn_packages_client_store_src_client_index_t_f1eccbfb68 = False
def fn_packages_client_store_src_client_index_t_f1eccbfb68(state):
    "Generated function: fn_packages_client_store_src_client_index_t_f1eccbfb68"
    global _linked_fn_packages_client_store_src_client_index_t_f1eccbfb68, unit_14bbb1ffb5c4, unit_5f1acd6a945c, unit_6d34bf98addb, unit_f3cec2912a92
    if not _linked_fn_packages_client_store_src_client_index_t_f1eccbfb68:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_2 as unit_14bbb1ffb5c4
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_5 as unit_6d34bf98addb
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_c as unit_f3cec2912a92
        _linked_fn_packages_client_store_src_client_index_t_f1eccbfb68 = True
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
                        return unit_14bbb1ffb5c4.fn_packages_client_store_src_client_index_t_b9f8d2260e(state)
                    def clone():
                        return value_3()
                    return _Function(unit_14bbb1ffb5c4.fn_packages_client_store_src_client_index_t_b9f8d2260e, invoke, clone, state._function_code(unit_14bbb1ffb5c4.fn_packages_client_store_src_client_index_t_b9f8d2260e), (state, ))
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
                        return unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_eda733c4da(state)
                    def clone():
                        return value_10()
                    return _Function(unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_eda733c4da, invoke, clone, state._function_code(unit_f3cec2912a92.fn_packages_client_store_src_client_index_t_eda733c4da), (state, ))
                value_11 = _roots.keep(value_10())
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_8, value_9, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("freeze")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("immer")
                _stmt_stack[-1].append(value_16)
                def value_17():
                    def invoke():
                        return unit_6d34bf98addb.fn_packages_client_store_src_client_index_t_101c360245(state)
                    def clone():
                        return value_17()
                    return _Function(unit_6d34bf98addb.fn_packages_client_store_src_client_index_t_101c360245, invoke, clone, state._function_code(unit_6d34bf98addb.fn_packages_client_store_src_client_index_t_101c360245), (state, ))
                value_18 = _roots.keep(value_17())
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_15, value_16, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell("produce")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("immer")
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke():
                        return unit_6d34bf98addb.fn_packages_client_store_src_client_index_t_101c360245(state)
                    def clone():
                        return value_24()
                    return _Function(unit_6d34bf98addb.fn_packages_client_store_src_client_index_t_101c360245, invoke, clone, state._function_code(unit_6d34bf98addb.fn_packages_client_store_src_client_index_t_101c360245), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleImportB_f4146a38f0(state, value_22, value_23, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _roots.keep(_Vector([value_7, value_14, value_21, value_28], 4))
                local_t2p_l170_ee05324780_29 = _roots.bind(_Cell(value_29))
            except (_Return, _Thrown) as _stmt_error:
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
                value_31 = local_t2p_l170_ee05324780_29
                _roots.operands[0].append(value_31)
                return value_31
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_src_client_index_t_dac99ab99b = False
def fn_packages_client_store_src_client_index_t_dac99ab99b(state, local_t2p_l213_82c75efeee_0, local_t2p_l214_0cab2ba1c0_1, local_t2p_l215_d22d0faa12_2, local_t2p_l216_8c17a7d239_3, local_t2p_l217_b4ca42f6f8_4):
    "Generated function: fn_packages_client_store_src_client_index_t_dac99ab99b"
    global _linked_fn_packages_client_store_src_client_index_t_dac99ab99b, unit_ed9069bbfe87
    if not _linked_fn_packages_client_store_src_client_index_t_dac99ab99b:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_a as unit_ed9069bbfe87
        _linked_fn_packages_client_store_src_client_index_t_dac99ab99b = True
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
                value_14 = unit_ed9069bbfe87.fn_packages_client_store_src_client_index_t_bf8c3c33fe(state, value_7, value_9, value_11, value_13)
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

_linked_fn_packages_client_store_src_client_index_t_650281b855 = False
def fn_packages_client_store_src_client_index_t_650281b855(state, local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1, local_t2p_l405_1e5446f27f_2, local_t2p_l406_d8306e591d_3):
    "Generated function: fn_packages_client_store_src_client_index_t_650281b855"
    global _linked_fn_packages_client_store_src_client_index_t_650281b855, unit_11a149723aa0, unit_8bbb157562b1
    if not _linked_fn_packages_client_store_src_client_index_t_650281b855:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_0 as unit_11a149723aa0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn_packages_client_store_src_client_index_t_650281b855 = True
    with state._heap.frame(state, (local_t2p_l403_6b35d8057f_0, local_t2p_l404_5f22ac6c13_1, local_t2p_l405_1e5446f27f_2, local_t2p_l406_d8306e591d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l404_5f22ac6c13_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l406_d8306e591d_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l403_6b35d8057f_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l406_d8306e591d_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsArg_100822____cadc64296b(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_11a149723aa0.fn_packages_client_store_src_client_index_t_0b5f1ce8f3(state, value_6, value_8, value_10, value_15)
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

_linked_fn_packages_client_store_src_client_index_t_19a40a3fd2 = False
def fn_packages_client_store_src_client_index_t_19a40a3fd2(state, local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1, local_t2p_l409_9f61996219_2, local_t2p_l410_988862de5b_3, local_t2p_l411_d1da75cbbd_4):
    "Generated function: fn_packages_client_store_src_client_index_t_19a40a3fd2"
    global _linked_fn_packages_client_store_src_client_index_t_19a40a3fd2, unit_73e301235121, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_src_client_index_t_19a40a3fd2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_src_client_index_t_19a40a3fd2 = True
    with state._heap.frame(state, (local_t2p_l407_abe4c55afc_0, local_t2p_l408_0278637f05_1, local_t2p_l409_9f61996219_2, local_t2p_l410_988862de5b_3, local_t2p_l411_d1da75cbbd_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l407_abe4c55afc_0.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                        _stmt_stack[-1].append(value_8)
                        local_t2p_l412_d6f2a82f83_8 = value_8
                        _roots.scopes[-1].append(local_t2p_l412_d6f2a82f83_8)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_10 = local_t2p_l412_d6f2a82f83_8
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = "setState"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsPreparePropertyKey_1225_dd1818e9d9(state, value_11, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l413_db0194291d_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l413_db0194291d_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_17 = local_t2p_l412_d6f2a82f83_8
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l413_db0194291d_15
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_38909____c557a763b0(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l414_2e85eb511f_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l414_2e85eb511f_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l414_2e85eb511f_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l412_d6f2a82f83_8
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l413_db0194291d_15
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_29 = _Cell("packages_client_store_src_client_index_ts:7808")
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell("devFreeze")
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(1.0)
                            _stmt_stack[-1].append(value_31)
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(True)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            def value_35():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return fn_packages_client_store_src_client_index_t_650281b855(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_35()
                                return _Function(fn_packages_client_store_src_client_index_t_650281b855, invoke, clone, state._function_code(fn_packages_client_store_src_client_index_t_650281b855), (state, ))
                            value_36 = _roots.keep(value_35())
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsModuleSourceCallable_69_08dd5262a5(state, value_29, value_30, value_31, value_32, value_33, value_34, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            with _roots.heap.scope_context:
                                try:
                                    value_42 = local_t2p_l411_d1da75cbbd_4.get()
                                    value_43 = _Cell(value_42)
                                    value_44 = _Vector([value_43], 1)
                                    local_t2p_l415_301f0c8f2d_44 = _roots.bind(_Cell(value_44))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_46 = _roots.keep(local_t2p_l415_301f0c8f2d_44)
                                value_47 = value_46
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("devFreeze")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(True)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallSource_89356____12dd39f000(state, value_39, value_41, value_48, value_49, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = True
                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93(2, (value_53,))
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _roots.keep(_Vector([value_52, value_55], 2))
                            local_t2p_l416_80449e707c_56 = _roots.bind(_Cell(value_56))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_58 = _roots.keep(local_t2p_l416_80449e707c_56)
                        value_59 = value_58
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = unit_73e301235121.fn_t2p_rt_core_ts_jsCallPropertyMember_1265_009f422039(state, value_24, value_26, value_28, value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = value_61
            except (_Return, _Thrown) as _stmt_error:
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
                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_877____a1ad7b7e93._empty_0
                _roots.operands[0].append(value_63)
                return value_63
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_store_src_client_index_t_aeefc37527 = False
def fn_packages_client_store_src_client_index_t_aeefc37527(state, local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4):
    "Generated function: fn_packages_client_store_src_client_index_t_aeefc37527"
    global _linked_fn_packages_client_store_src_client_index_t_aeefc37527, unit_6d34bf98addb
    if not _linked_fn_packages_client_store_src_client_index_t_aeefc37527:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_5 as unit_6d34bf98addb
        _linked_fn_packages_client_store_src_client_index_t_aeefc37527 = True
    with state._heap.frame(state, (local_t2p_l515_5a7553e71f_0, local_t2p_l516_ae30b01bc5_1, local_t2p_l517_0d317d136f_2, local_t2p_l518_0660c091ee_3, local_t2p_l519_8cffd8b1b1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l515_5a7553e71f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l519_8cffd8b1b1_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l516_ae30b01bc5_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l517_0d317d136f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6d34bf98addb.fn_packages_client_store_src_client_index_t_57b5ac3988(state, value_7, value_9, value_11, value_13)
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

_linked_fn_packages_client_store_src_client_index_t_e3cc5ef527 = False
def fn_packages_client_store_src_client_index_t_e3cc5ef527(state) -> None:
    "Generated function: fn_packages_client_store_src_client_index_t_e3cc5ef527"
    global _linked_fn_packages_client_store_src_client_index_t_e3cc5ef527, unit_5f0f0cb32e4c
    if not _linked_fn_packages_client_store_src_client_index_t_e3cc5ef527:
        from harness._translated.units.packages.client.store.src.client.index_65d28b8bbb.functions import part_1 as unit_5f0f0cb32e4c
        _linked_fn_packages_client_store_src_client_index_t_e3cc5ef527 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = unit_5f0f0cb32e4c.fn_packages_client_store_src_client_index_t_43e778d6b7(state)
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
