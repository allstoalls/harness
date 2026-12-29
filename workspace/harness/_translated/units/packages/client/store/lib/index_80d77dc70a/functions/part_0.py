# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797 = False
def fn_packages_client_store_lib_index_js_mapsE_14c2dfe797(state, local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4):
    "Generated function: fn_packages_client_store_lib_index_js_mapsE_14c2dfe797"
    global _linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_packages_client_store_lib_index_js_mapsE_14c2dfe797 = True
    with state._heap.frame(state, (local_t2p_l53_5fc9cb59f5_0, local_t2p_l54_0591951947_1, local_t2p_l55_88de113ff7_2, local_t2p_l56_3eec12e389_3, local_t2p_l57_b6d032597d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l56_3eec12e389_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("size")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l57_b6d032597d_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("size")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_15)
                value_17 = not (value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_20)
                if value_21:
                    _stmt_stack.append([])
                    try:
                        value_22 = False
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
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
                        value_24 = local_t2p_l56_3eec12e389_3.get()
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsForOfStart_282171____ad3381fc82(state, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l58_6c79e4146d_26 = _roots.bind(_Cell(value_26))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_28 = local_t2p_l58_6c79e4146d_26.get()
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(0.0)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_29, value_30)
                        local_t2p_l59_1390630493_31 = value_31
                    except (_Return, _Thrown) as _stmt_error:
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
                                            value_35 = local_t2p_l59_1390630493_31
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
                                                nonlocal local_t2p_l59_1390630493_31
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_39 = local_t2p_l58_6c79e4146d_26.get()
                                                        _stmt_stack[-1].append(value_39)
                                                        value_40 = _Cell(value_39)
                                                        _stmt_stack[-1].append(value_40)
                                                        value_41 = local_t2p_l59_1390630493_31
                                                        value_42 = _Cell(value_41)
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfAt_287012____0c06e1dc07(state, value_40, value_42)
                                                        _stmt_stack[-1].append(value_43)
                                                        value_44 = _Cell(value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsArrayOf_396999____4efb32e275(state, value_44)
                                                        _stmt_stack[-1].append(value_45)
                                                        local_t2p_l60_9f8a8b22eb_45 = _roots.bind(_Cell(value_45))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l61_2f58a2b6a6_46 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_48 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_50 = local_t2p_l60_9f8a8b22eb_45.get()
                                                                            _stmt_stack[-1].append(value_50)
                                                                            value_51 = _Cell(value_50)
                                                                            _stmt_stack[-1].append(value_51)
                                                                            value_52 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_52)
                                                                            value_53 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_51, value_52)
                                                                            _stmt_stack[-1].append(value_53)
                                                                            local_t2p_l61_2f58a2b6a6_46.value = value_53
                                                                    except _Thrown as value_49:
                                                                        if value_49.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l62_b3013a9588_53 = _roots.bind(_Cell(value_49.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_55 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_57():
                                                                                                nonlocal local_t2p_l59_1390630493_31
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_58 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_60 = local_t2p_l60_9f8a8b22eb_45.get()
                                                                                                                _stmt_stack[-1].append(value_60)
                                                                                                                value_61 = _Cell(value_60)
                                                                                                                _stmt_stack[-1].append(value_61)
                                                                                                                value_62 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_61)
                                                                                                        except _Thrown as value_59:
                                                                                                            if value_59.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l63_db453540ac_62 = _roots.bind(_Cell(value_59.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_59:
                                                                                                        value_58 = value_59
                                                                                                    if not isinstance(value_58, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_58):
                                                                                                                pass
                                                                                                        except BaseException as value_59:
                                                                                                            value_58 = value_59
                                                                                                    if value_58 is not None:
                                                                                                        raise value_58
                                                                                            value_57()
                                                                                        except _Thrown as value_56:
                                                                                            if value_56.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l64_adcd6ff785_63 = _roots.bind(_Cell(value_56.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_56:
                                                                                        value_55 = value_56
                                                                                    if not isinstance(value_55, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_55):
                                                                                                pass
                                                                                        except BaseException as value_56:
                                                                                            value_55 = value_56
                                                                                    if value_55 is not None:
                                                                                        raise value_55
                                                                                with _roots.heap.statement_context:
                                                                                    value_65 = local_t2p_l62_b3013a9588_53.get()
                                                                                    _stmt_stack[-1].append(value_65)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_65, True)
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
                                                            value_66 = local_t2p_l61_2f58a2b6a6_46.get()
                                                            _stmt_stack[-1].append(value_66)
                                                            value_67 = value_66
                                                        local_t2p_l65_f9c133897b_67 = value_67
                                                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_67)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l66_5e235f308e_68 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_70 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_72 = local_t2p_l60_9f8a8b22eb_45.get()
                                                                            _stmt_stack[-1].append(value_72)
                                                                            value_73 = _Cell(value_72)
                                                                            _stmt_stack[-1].append(value_73)
                                                                            value_74 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_74)
                                                                            value_75 = unit_de618a50001c.fn_t2p_rt_core_ts_jsDestructureGet_397829___451f35a165(state, value_73, value_74)
                                                                            _stmt_stack[-1].append(value_75)
                                                                            local_t2p_l66_5e235f308e_68.value = value_75
                                                                    except _Thrown as value_71:
                                                                        if value_71.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l67_c324e1f797_75 = _roots.bind(_Cell(value_71.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_77 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_79():
                                                                                                nonlocal local_t2p_l59_1390630493_31
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_80 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_82 = local_t2p_l60_9f8a8b22eb_45.get()
                                                                                                                _stmt_stack[-1].append(value_82)
                                                                                                                value_83 = _Cell(value_82)
                                                                                                                _stmt_stack[-1].append(value_83)
                                                                                                                value_84 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsDestructureClose_399088_85db56ab3e(state, value_83)
                                                                                                        except _Thrown as value_81:
                                                                                                            if value_81.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l68_7c1e8a52bd_84 = _roots.bind(_Cell(value_81.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_81:
                                                                                                        value_80 = value_81
                                                                                                    if not isinstance(value_80, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_80):
                                                                                                                pass
                                                                                                        except BaseException as value_81:
                                                                                                            value_80 = value_81
                                                                                                    if value_80 is not None:
                                                                                                        raise value_80
                                                                                            value_79()
                                                                                        except _Thrown as value_78:
                                                                                            if value_78.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l69_b7c6e616fa_85 = _roots.bind(_Cell(value_78.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_78:
                                                                                        value_77 = value_78
                                                                                    if not isinstance(value_77, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_77):
                                                                                                pass
                                                                                        except BaseException as value_78:
                                                                                            value_77 = value_78
                                                                                    if value_77 is not None:
                                                                                        raise value_77
                                                                                with _roots.heap.statement_context:
                                                                                    value_87 = local_t2p_l67_c324e1f797_75.get()
                                                                                    _stmt_stack[-1].append(value_87)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_87, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_71:
                                                                    value_70 = value_71
                                                                if not isinstance(value_70, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_70):
                                                                            pass
                                                                    except BaseException as value_71:
                                                                        value_70 = value_71
                                                                if value_70 is not None:
                                                                    raise value_70
                                                            value_88 = local_t2p_l66_5e235f308e_68.get()
                                                            _stmt_stack[-1].append(value_88)
                                                            value_89 = value_88
                                                        local_t2p_l70_df915044d4_89 = value_89
                                                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_89)
                                                    with _roots.heap.statement_context:
                                                        value_91 = local_t2p_l60_9f8a8b22eb_45.get()
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_93)
                                                        value_94 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsDestructureFinish_39875_9482055e31(state, value_92, value_93)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_95 = local_t2p_l57_b6d032597d_4.get()
                                                                        local_t2p_l71_410ee583b3_95 = value_95
                                                                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_95)
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    with _roots.heap.statement_context:
                                                                        value_97 = local_t2p_l71_410ee583b3_95
                                                                        value_98 = _Cell(value_97)
                                                                        _stmt_stack[-1].append(value_98)
                                                                        value_99 = "has"
                                                                        value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_99,))
                                                                        _stmt_stack[-1].append(value_100)
                                                                        value_101 = _Cell(value_100)
                                                                        _stmt_stack[-1].append(value_101)
                                                                        value_102 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_98, value_101)
                                                                        _stmt_stack[-1].append(value_102)
                                                                        local_t2p_l72_8a8b358134_102 = value_102
                                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_102)
                                                                    with _roots.heap.statement_context:
                                                                        value_104 = local_t2p_l71_410ee583b3_95
                                                                        value_105 = _Cell(value_104)
                                                                        _stmt_stack[-1].append(value_105)
                                                                        value_106 = local_t2p_l72_8a8b358134_102
                                                                        value_107 = _Cell(value_106)
                                                                        _stmt_stack[-1].append(value_107)
                                                                        value_108 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_105, value_107)
                                                                        _stmt_stack[-1].append(value_108)
                                                                        local_t2p_l73_0c46b7f83c_108 = value_108
                                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_108)
                                                                    value_110 = local_t2p_l73_0c46b7f83c_108
                                                                    value_111 = _Cell(value_110)
                                                                    _stmt_stack[-1].append(value_111)
                                                                    value_112 = local_t2p_l71_410ee583b3_95
                                                                    value_113 = _Cell(value_112)
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = local_t2p_l72_8a8b358134_102
                                                                    value_115 = _Cell(value_114)
                                                                    _stmt_stack[-1].append(value_115)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_116 = local_t2p_l65_f9c133897b_67
                                                                            value_117 = _Cell(value_116)
                                                                            value_118 = _Vector([value_117], 1)
                                                                            local_t2p_l74_dfd2936577_118 = _roots.bind(_Cell(value_118))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_120 = _roots.keep(local_t2p_l74_dfd2936577_118)
                                                                        value_121 = value_120
                                                                    value_122 = _Cell(value_121)
                                                                    _stmt_stack[-1].append(value_122)
                                                                    value_123 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_111, value_113, value_115, value_122)
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = value_123
                                                                value_125 = _Cell(value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_125)
                                                                value_127 = not (value_126)
                                                                value_128 = value_127
                                                                value_129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_128,))
                                                                _stmt_stack[-1].append(value_129)
                                                                local_t2p_l75_8904cfc5f1_129 = value_129
                                                                _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_129)
                                                            value_131 = local_t2p_l75_8904cfc5f1_129
                                                            value_132 = _Cell(value_131)
                                                            _stmt_stack[-1].append(value_132)
                                                            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                                                            if value_133:
                                                                value_135 = local_t2p_l75_8904cfc5f1_129
                                                                value_134 = value_135
                                                            else:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_136 = _Cell("Object")
                                                                        _stmt_stack[-1].append(value_136)
                                                                        value_137 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_137)
                                                                        value_138 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_136, value_137)
                                                                        _stmt_stack[-1].append(value_138)
                                                                        local_t2p_l76_7abea40ec6_138 = value_138
                                                                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_138)
                                                                    with _roots.heap.statement_context:
                                                                        value_140 = local_t2p_l76_7abea40ec6_138
                                                                        value_141 = _Cell(value_140)
                                                                        _stmt_stack[-1].append(value_141)
                                                                        value_142 = "is"
                                                                        value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_142,))
                                                                        _stmt_stack[-1].append(value_143)
                                                                        value_144 = _Cell(value_143)
                                                                        _stmt_stack[-1].append(value_144)
                                                                        value_145 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_141, value_144)
                                                                        _stmt_stack[-1].append(value_145)
                                                                        local_t2p_l77_93acd82ba8_145 = value_145
                                                                        _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_145)
                                                                    with _roots.heap.statement_context:
                                                                        value_147 = local_t2p_l76_7abea40ec6_138
                                                                        value_148 = _Cell(value_147)
                                                                        _stmt_stack[-1].append(value_148)
                                                                        value_149 = local_t2p_l77_93acd82ba8_145
                                                                        value_150 = _Cell(value_149)
                                                                        _stmt_stack[-1].append(value_150)
                                                                        value_151 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_148, value_150)
                                                                        _stmt_stack[-1].append(value_151)
                                                                        local_t2p_l78_74f2c69a00_151 = value_151
                                                                        _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_151)
                                                                    value_153 = local_t2p_l78_74f2c69a00_151
                                                                    value_154 = _Cell(value_153)
                                                                    _stmt_stack[-1].append(value_154)
                                                                    value_155 = local_t2p_l76_7abea40ec6_138
                                                                    value_156 = _Cell(value_155)
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = local_t2p_l77_93acd82ba8_145
                                                                    value_158 = _Cell(value_157)
                                                                    _stmt_stack[-1].append(value_158)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_159 = local_t2p_l70_df915044d4_89
                                                                            value_160 = _Cell(value_159)
                                                                            _stmt_stack[-1].append(value_160)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_161 = local_t2p_l57_b6d032597d_4.get()
                                                                                    local_t2p_l79_e582939d8a_161 = value_161
                                                                                    _roots.scopes[-1].append(local_t2p_l79_e582939d8a_161)
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                with _roots.heap.statement_context:
                                                                                    value_163 = local_t2p_l79_e582939d8a_161
                                                                                    value_164 = _Cell(value_163)
                                                                                    _stmt_stack[-1].append(value_164)
                                                                                    value_165 = "get"
                                                                                    value_166 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_165,))
                                                                                    _stmt_stack[-1].append(value_166)
                                                                                    value_167 = _Cell(value_166)
                                                                                    _stmt_stack[-1].append(value_167)
                                                                                    value_168 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_164, value_167)
                                                                                    _stmt_stack[-1].append(value_168)
                                                                                    local_t2p_l80_57d75c6e32_168 = value_168
                                                                                    _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_168)
                                                                                with _roots.heap.statement_context:
                                                                                    value_170 = local_t2p_l79_e582939d8a_161
                                                                                    value_171 = _Cell(value_170)
                                                                                    _stmt_stack[-1].append(value_171)
                                                                                    value_172 = local_t2p_l80_57d75c6e32_168
                                                                                    value_173 = _Cell(value_172)
                                                                                    _stmt_stack[-1].append(value_173)
                                                                                    value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_171, value_173)
                                                                                    _stmt_stack[-1].append(value_174)
                                                                                    local_t2p_l81_ac80d6242e_174 = value_174
                                                                                    _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_174)
                                                                                value_176 = local_t2p_l81_ac80d6242e_174
                                                                                value_177 = _Cell(value_176)
                                                                                _stmt_stack[-1].append(value_177)
                                                                                value_178 = local_t2p_l79_e582939d8a_161
                                                                                value_179 = _Cell(value_178)
                                                                                _stmt_stack[-1].append(value_179)
                                                                                value_180 = local_t2p_l80_57d75c6e32_168
                                                                                value_181 = _Cell(value_180)
                                                                                _stmt_stack[-1].append(value_181)
                                                                                with _roots.heap.scope_context:
                                                                                    try:
                                                                                        value_182 = local_t2p_l65_f9c133897b_67
                                                                                        value_183 = _Cell(value_182)
                                                                                        value_184 = _Vector([value_183], 1)
                                                                                        local_t2p_l82_620cd159b2_184 = _roots.bind(_Cell(value_184))
                                                                                    finally:
                                                                                        if _stmt_heap.tables:
                                                                                            _stmt_heap.work += 1
                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                _stmt_heap.collect()
                                                                                    value_186 = _roots.keep(local_t2p_l82_620cd159b2_184)
                                                                                    value_187 = value_186
                                                                                value_188 = _Cell(value_187)
                                                                                _stmt_stack[-1].append(value_188)
                                                                                value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_177, value_179, value_181, value_188)
                                                                                _stmt_stack[-1].append(value_189)
                                                                                value_190 = value_189
                                                                            value_191 = _Cell(value_190)
                                                                            _stmt_stack[-1].append(value_191)
                                                                            value_192 = _roots.keep(_Vector([value_160, value_191], 2))
                                                                            local_t2p_l83_8862fa430a_192 = _roots.bind(_Cell(value_192))
                                                                        value_194 = _roots.keep(local_t2p_l83_8862fa430a_192)
                                                                        value_195 = value_194
                                                                    value_196 = _Cell(value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_154, value_156, value_158, value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = value_197
                                                                value_199 = _Cell(value_198)
                                                                _stmt_stack[-1].append(value_199)
                                                                value_200 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_199)
                                                                value_201 = not (value_200)
                                                                value_202 = value_201
                                                                value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_202,))
                                                                _stmt_stack[-1].append(value_203)
                                                                value_134 = value_203
                                                            value_204 = _roots.keep(value_134)
                                                        value_205 = _Cell(value_204)
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_205)
                                                        if value_206:
                                                            with _roots.heap.statement_context:
                                                                value_207 = False
                                                                value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_207,))
                                                                _stmt_stack[-1].append(value_208)
                                                                raise _Return(value_208)
                                                        else:
                                                            pass
                                            value_38()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_209():
                                                nonlocal local_t2p_l59_1390630493_31
                                                _stmt_stack.append([])
                                                try:
                                                    value_210 = local_t2p_l58_6c79e4146d_26.get()
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = _Cell(value_210)
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = local_t2p_l59_1390630493_31
                                                    value_213 = value_212 + 1.0
                                                    value_214 = _Cell(value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsForOfNext_285485____39aeb43045(state, value_211, value_214)
                                                    local_t2p_l59_1390630493_31 = value_215
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_209()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_34:
                                if value_34.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l84_b80febd6a6_215 = _roots.bind(_Cell(value_34.value))
                                        with _roots.heap.statement_context:
                                            value_217 = None
                                            try:
                                                try:
                                                    def value_219():
                                                        nonlocal local_t2p_l59_1390630493_31
                                                        with _roots.heap.statement_context:
                                                            value_220 = local_t2p_l58_6c79e4146d_26.get()
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = _Cell(value_220)
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_221)
                                                    value_219()
                                                except _Thrown as value_218:
                                                    if value_218.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l85_d19e62c43f_222 = _roots.bind(_Cell(value_218.value))
                                                    else:
                                                        raise
                                            except BaseException as value_218:
                                                value_217 = value_218
                                            if not isinstance(value_217, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_217):
                                                        pass
                                                except BaseException as value_218:
                                                    value_217 = value_218
                                            if value_217 is not None:
                                                raise value_217
                                        _stmt_stack.append([])
                                        try:
                                            value_224 = local_t2p_l84_b80febd6a6_215.get()
                                            _stmt_stack[-1].append(value_224)
                                            raise _Thrown("_exception_e18b50ad06c684", value_224, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                        value_225 = local_t2p_l58_6c79e4146d_26.get()
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = _Cell(value_225)
                                        _stmt_stack[-1].append(value_226)
                                        value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsForOfClose_284633____76ff77c29e(state, value_226)
                                    except (_Return, _Thrown) as _stmt_error:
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
                value_228 = True
                value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_228,))
                _stmt_stack[-1].append(value_229)
                raise _Return(value_229)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_230 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_230)
                raise _Return(value_230)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731 = False
def fn_packages_client_store_lib_index_js_t2p_c_01394b5731(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_01394b5731"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731, unit_c5fed1039dd5
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_packages_client_store_lib_index_js_t2p_c_01394b5731 = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l172_329f1406cf_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l171_a234491217_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l174_40543aba3e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_packages_client_store_lib_index_js_mapsE_14c2dfe797(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc = False
def fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc(state, local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3, local_t2p_l319_55f9447d0a_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc, unit_530bf66cb1b8
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc:
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_c as unit_530bf66cb1b8
        _linked_fn_packages_client_store_lib_index_js_t2p_c_a73e1ec1fc = True
    with state._heap.frame(state, (local_t2p_l315_124c45f2b1_0, local_t2p_l316_152145f1e3_1, local_t2p_l317_421895d534_2, local_t2p_l318_9016ab678c_3, local_t2p_l319_55f9447d0a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l315_124c45f2b1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l319_55f9447d0a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l316_152145f1e3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l317_421895d534_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_530bf66cb1b8.fn_packages_client_store_lib_index_js_t2p_f_f79cdbb98a(state, value_7, value_9, value_11, value_13)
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

_linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8 = False
def fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8(state, local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l383_c3ad26a57c_4):
    "Generated function: fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8"
    global _linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8, unit_c5fed1039dd5, unit_f6e44bf2cef1
    if not _linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.packages.client.store.lib.index_80d77dc70a.functions import part_8 as unit_f6e44bf2cef1
        _linked_fn_packages_client_store_lib_index_js_t2p_c_f6c8de40b8 = True
    with state._heap.frame(state, (local_t2p_l379_bc5cb47596_0, local_t2p_l380_2a14d53fa9_1, local_t2p_l381_1f63369ed3_2, local_t2p_l382_eec980ca0d_3, local_t2p_l383_c3ad26a57c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l379_bc5cb47596_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l383_c3ad26a57c_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l380_2a14d53fa9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l381_1f63369ed3_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l383_c3ad26a57c_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f6e44bf2cef1.fn_packages_client_store_lib_index_js_t2p_f_9a50e26be6(state, value_7, value_9, value_11, value_13, value_18)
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
