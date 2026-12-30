# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2 = False
def fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2(state, local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5, local_t2p_l69_b7c6e616fa_6, local_t2p_l70_df915044d4_7, local_t2p_l71_410ee583b3_8):
    "Generated function: fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2"
    global _linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_2423____bb72e4f1a2 = True
    with state._heap.frame(state, (local_t2p_l63_db453540ac_0, local_t2p_l64_adcd6ff785_1, local_t2p_l65_f9c133897b_2, local_t2p_l66_5e235f308e_3, local_t2p_l67_c324e1f797_4, local_t2p_l68_7c1e8a52bd_5, local_t2p_l69_b7c6e616fa_6, local_t2p_l70_df915044d4_7, local_t2p_l71_410ee583b3_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l68_7c1e8a52bd_5.get()
                        local_t2p_l72_8a8b358134_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_12 = "props"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        local_t2p_l73_0c46b7f83c_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_15 = local_t2p_l69_b7c6e616fa_6.get()
                            local_t2p_l74_dfd2936577_15 = value_15
                            _roots.scopes[-1].append(local_t2p_l74_dfd2936577_15)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_17 = local_t2p_l72_8a8b358134_10
                            value_18 = _Cell(value_17)
                            _stmt_stack[-1].append(value_18)
                            value_19 = local_t2p_l73_0c46b7f83c_13
                            value_20 = _Cell(value_19)
                            _stmt_stack[-1].append(value_20)
                            value_21 = local_t2p_l74_dfd2936577_15
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = _Cell(True)
                            _stmt_stack[-1].append(value_23)
                            value_24 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_18, value_20, value_22, value_23)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_25 = local_t2p_l74_dfd2936577_15
                        value_26 = value_25
                    value_27 = _roots.keep(value_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_28 = local_t2p_l68_7c1e8a52bd_5.get()
                        local_t2p_l75_8904cfc5f1_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_28)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_30 = "context"
                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                        local_t2p_l76_7abea40ec6_31 = value_31
                        _roots.scopes[-1].append(local_t2p_l76_7abea40ec6_31)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_33 = local_t2p_l70_df915044d4_7.get()
                            local_t2p_l77_93acd82ba8_33 = value_33
                            _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_33)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_35 = local_t2p_l75_8904cfc5f1_28
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l76_7abea40ec6_31
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l77_93acd82ba8_33
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(True)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_36, value_38, value_40, value_41)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = local_t2p_l77_93acd82ba8_33
                        value_44 = value_43
                    value_45 = _roots.keep(value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = local_t2p_l68_7c1e8a52bd_5.get()
                        local_t2p_l78_74f2c69a00_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_46)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_48 = "refs"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        local_t2p_l79_e582939d8a_49 = value_49
                        _roots.scopes[-1].append(local_t2p_l79_e582939d8a_49)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_51 = local_t2p_l64_adcd6ff785_1.get()
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_52)
                            _stmt_stack[-1].append(value_53)
                            local_t2p_l80_57d75c6e32_53 = value_53
                            _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_53)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_55 = local_t2p_l78_74f2c69a00_46
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = local_t2p_l79_e582939d8a_49
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = local_t2p_l80_57d75c6e32_53
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(True)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_56, value_58, value_60, value_61)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_63 = local_t2p_l80_57d75c6e32_53
                        value_64 = value_63
                    value_65 = _roots.keep(value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_66 = local_t2p_l68_7c1e8a52bd_5.get()
                        local_t2p_l81_ac80d6242e_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_66)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_68 = "updater"
                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                        local_t2p_l82_620cd159b2_69 = value_69
                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_69)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                try:
                                    value_71 = local_t2p_l71_410ee583b3_8.get()
                                    local_t2p_l83_8862fa430a_71 = value_71
                                    _roots.scopes[-1].append(local_t2p_l83_8862fa430a_71)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_73 = local_t2p_l83_8862fa430a_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_74)
                                if value_75:
                                    value_77 = local_t2p_l83_8862fa430a_71
                                    value_76 = value_77
                                else:
                                    value_78 = local_t2p_l63_db453540ac_0.get()
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_76 = value_80
                                value_81 = _roots.keep(value_76)
                            local_t2p_l84_b80febd6a6_81 = value_81
                            _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_81)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l81_ac80d6242e_66
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l82_620cd159b2_69
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l84_b80febd6a6_81
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell(True)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_84, value_86, value_88, value_89)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_91 = local_t2p_l84_b80febd6a6_81
                        value_92 = value_91
                    value_93 = _roots.keep(value_92)
            except (_Return, _Thrown) as _stmt_error:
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
                value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_94)
                return value_94
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f = False
def fn_chunk_react_mjs_t2p_fn_3307____93f25f452f(state, local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4):
    "Generated function: fn_chunk_react_mjs_t2p_fn_3307____93f25f452f"
    global _linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f, unit_1cfbceb24bad, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_3 as unit_1cfbceb24bad
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn_chunk_react_mjs_t2p_fn_3307____93f25f452f = True
    with state._heap.frame(state, (local_t2p_l150_e87f8ce08f_0, local_t2p_l151_9fc4f6207a_1, local_t2p_l152_3241db987f_2, local_t2p_l153_32630c5be0_3, local_t2p_l154_d6377fcd0c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("escaperLookup")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l155_a896252f35_8 = value_8
                _roots.scopes[-1].append(local_t2p_l155_a896252f35_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l155_a896252f35_8
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_11, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l155_a896252f35_8
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_17 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l156_cfe87aebb9_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l156_cfe87aebb9_17
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell("=")
                        _stmt_stack[-1].append(value_21)
                        value_22 = "=0"
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_20, value_21, value_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_26 = local_t2p_l156_cfe87aebb9_17
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(":")
                        _stmt_stack[-1].append(value_28)
                        value_29 = "=2"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_27, value_28, value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_33 = local_t2p_l156_cfe87aebb9_17
                    value_34 = value_33
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_16, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = "$"
                value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                with _roots.heap.scope_context:
                    try:
                        value_40 = local_t2p_l154_d6377fcd0c_4.get()
                        local_t2p_l157_50fb04dc1b_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_40)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l157_50fb04dc1b_40
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = "replace"
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_43, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l158_d72a5b5a82_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l157_50fb04dc1b_40
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l158_d72a5b5a82_47
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l159_6525af1b89_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l159_6525af1b89_53)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_55 = local_t2p_l159_6525af1b89_53
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l157_50fb04dc1b_40
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l158_d72a5b5a82_47
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_61 = _Cell("/[=:]/g")
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell("")
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(1.0)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell("function(match){return escaperLookup[match]}")
                            _stmt_stack[-1].append(value_66)
                            value_67 = _Cell(True)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(True)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l155_a896252f35_8
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            def value_71(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_3396____5428638350(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_72 = capture0.get()
                                    value_73 = _Cell(value_72)
                                    return value_71(value_73)
                                return _Function(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_3396____5428638350, invoke, clone, state._function_code(unit_1cfbceb24bad.fn_chunk_react_mjs_t2p_call_3396____5428638350), (state, capture0,))
                            value_74 = _roots.keep(value_71(value_70))
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_64, value_65, value_66, value_67, value_68, value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _roots.keep(_Vector([value_63, value_77], 2))
                            local_t2p_l160_dba3228c45_78 = _roots.bind(_Cell(value_78))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_80 = _roots.keep(local_t2p_l160_dba3228c45_78)
                        value_81 = value_80
                    value_82 = _Cell(value_81)
                    _stmt_stack[-1].append(value_82)
                    value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_56, value_58, value_60, value_82)
                    _stmt_stack[-1].append(value_83)
                    value_84 = value_83
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_39, value_85)
                _stmt_stack[-1].append(value_86)
                _roots.operands[0].append(value_86)
                return value_86
            except (_Return, _Thrown) as _stmt_error:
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
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_87)
                return value_87
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75 = False
def fn_chunk_react_mjs_t2p_call_3627____747af62f75(state, local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_3627____747af62f75"
    global _linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75, unit_a50ec028897b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_a as unit_a50ec028897b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_mjs_t2p_call_3627____747af62f75 = True
    with state._heap.frame(state, (local_t2p_l242_b6edf2537f_0, local_t2p_l243_ca8ea9adc4_1, local_t2p_l244_a1c0e986e2_2, local_t2p_l245_2dbae27358_3, local_t2p_l246_0cb76d6b74_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l242_b6edf2537f_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l246_0cb76d6b74_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l243_ca8ea9adc4_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l244_a1c0e986e2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l245_2dbae27358_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l246_0cb76d6b74_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a50ec028897b.fn_chunk_react_mjs_t2p_fn_3627____63483f06ec(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5 = False
def fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5(state, local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2, local_t2p_l598_9c43c683aa_3):
    "Generated function: fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5"
    global _linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5, unit_bf63f832f1f1
    if not _linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_2 as unit_bf63f832f1f1
        _linked_fn_chunk_react_mjs_t2p_call_1638____0c8ee509d5 = True
    with state._heap.frame(state, (local_t2p_l595_702cd2a90c_0, local_t2p_l596_a29b823e1a_1, local_t2p_l597_1c17ea01e4_2, local_t2p_l598_9c43c683aa_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l598_9c43c683aa_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l595_702cd2a90c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l596_a29b823e1a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l597_1c17ea01e4_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_bf63f832f1f1.fn_chunk_react_mjs_t2p_fn_1638____029e97c676(state, value_6, value_8, value_10, value_12)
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

_linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098 = False
def fn_chunk_react_mjs_t2p_call_8755____63f7191098(state, local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_8755____63f7191098"
    global _linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098, unit_f7fbc2355203
    if not _linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_7 as unit_f7fbc2355203
        _linked_fn_chunk_react_mjs_t2p_call_8755____63f7191098 = True
    with state._heap.frame(state, (local_t2p_l676_0cbaeab165_0, local_t2p_l677_94601467aa_1, local_t2p_l678_6c87c6a3ff_2, local_t2p_l679_59386d15de_3, local_t2p_l680_60d4bff0cf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l676_0cbaeab165_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l680_60d4bff0cf_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l677_94601467aa_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l678_6c87c6a3ff_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l679_59386d15de_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f7fbc2355203.fn_chunk_react_mjs_t2p_fn_8755____1bab879a79(state, value_7, value_9, value_11, value_13, value_15)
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

_linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810 = False
def fn_chunk_react_mjs_t2p_fn_8907____537b640810(state, local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1, local_t2p_l731_e461b371ea_2, local_t2p_l732_e28acc78b3_3, local_t2p_l733_6213e045f8_4, local_t2p_l734_5594816b35_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8907____537b640810"
    global _linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810, unit_232313f05355, unit_4d89f1d7a209, unit_73e301235121, unit_978244ecfe9e, unit_a28d0c353178, unit_c6ab4ad0ba78, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_9 as unit_c6ab4ad0ba78
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_8907____537b640810 = True
    with state._heap.frame(state, (local_t2p_l729_b24802e782_0, local_t2p_l730_a369769739_1, local_t2p_l731_e461b371ea_2, local_t2p_l732_e28acc78b3_3, local_t2p_l733_6213e045f8_4, local_t2p_l734_5594816b35_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l729_b24802e782_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_13 = local_t2p_l734_5594816b35_5.get()
                                _stmt_stack[-1].append(value_13)
                                value_14 = _Cell(value_13)
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell("")
                                _stmt_stack[-1].append(value_15)
                                value_16 = _Cell(1.0)
                                _stmt_stack[-1].append(value_16)
                                value_17 = _Cell("function(child){return child}")
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(True)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell(True)
                                _stmt_stack[-1].append(value_19)
                                def value_20():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8954____1632c9cdda(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_20()
                                    return _Function(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8954____1632c9cdda, invoke, clone, state._function_code(unit_c6ab4ad0ba78.fn_chunk_react_mjs_t2p_call_8954____1632c9cdda), (state, ))
                                value_21 = _roots.keep(value_20())
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_15, value_16, value_17, value_18, value_19, value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell(value_23)
                                _stmt_stack[-1].append(value_24)
                                value_25 = _roots.keep(_Vector([value_14, value_24], 2))
                                local_t2p_l735_f2e3b34d93_25 = _roots.bind(_Cell(value_25))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_27 = _roots.keep(local_t2p_l735_f2e3b34d93_25)
                            value_28 = value_27
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell("mapChildren")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_29, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l736_ceda6febf0_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l736_ceda6febf0_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = local_t2p_l736_ceda6febf0_32
                    value_35 = _Cell(value_34)
                    _stmt_stack[-1].append(value_35)
                    value_36 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_35)
                    if value_36:
                        value_38 = local_t2p_l736_ceda6febf0_32
                        value_37 = value_38
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_39 = _Vector([], 0)
                                local_t2p_l737_ae3796d40f_39 = _roots.bind(_Cell(value_39))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = _roots.keep(local_t2p_l737_ae3796d40f_39)
                            value_42 = value_41
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_43)
                        _stmt_stack[-1].append(value_44)
                        value_37 = value_44
                    value_45 = _roots.keep(value_37)
                _roots.operands[0].append(value_45)
                return value_45
            except (_Return, _Thrown) as _stmt_error:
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
                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_46)
                return value_46
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a = False
def fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a(state, local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2, local_t2p_l746_59fb67cb5d_3, local_t2p_l747_6887dac200_4, local_t2p_l748_c69dc87999_5):
    "Generated function: fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a"
    global _linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a = True
    with state._heap.frame(state, (local_t2p_l743_aba8945b7f_0, local_t2p_l744_2ee26dfba0_1, local_t2p_l745_f8b0d923a9_2, local_t2p_l746_59fb67cb5d_3, local_t2p_l747_6887dac200_4, local_t2p_l748_c69dc87999_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l743_aba8945b7f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                with _roots.heap.scope_context:
                    try:
                        value_13 = local_t2p_l748_c69dc87999_5.get()
                        value_14 = _Cell(value_13)
                        value_15 = _Vector([value_14], 1)
                        local_t2p_l749_43b5bcfde9_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l749_43b5bcfde9_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("isValidElement")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_10, value_12, value_19, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_23)
                value_25 = not (value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = _Cell("Error")
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(True)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_30, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = "React.Children.only expected to receive a single React element child."
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                value_38 = _Cell(value_37)
                                value_39 = _Vector([value_38], 1)
                                local_t2p_l750_a99328a5cb_39 = _roots.bind(_Cell(value_39))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_41 = _roots.keep(local_t2p_l750_a99328a5cb_39)
                            value_42 = value_41
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("Error")
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(True)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_33, value_35, value_43, value_44, value_45)
                        _stmt_stack[-1].append(value_46)
                        raise _Thrown("_exception_e18b50ad06c684", value_46, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_47 = local_t2p_l748_c69dc87999_5.get()
                _stmt_stack[-1].append(value_47)
                raise _Return(value_47)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_48)
                raise _Return(value_48)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702 = False
def fn_chunk_react_mjs_t2p_call_8995____69eda0d702(state, local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3, local_t2p_l755_ee96717f92_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_8995____69eda0d702"
    global _linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_mjs_t2p_call_8995____69eda0d702 = True
    with state._heap.frame(state, (local_t2p_l751_0ff01b33b6_0, local_t2p_l752_f592c34038_1, local_t2p_l753_373fe7cb50_2, local_t2p_l754_13cbea76dc_3, local_t2p_l755_ee96717f92_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l751_0ff01b33b6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l755_ee96717f92_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l752_f592c34038_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l753_373fe7cb50_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l754_13cbea76dc_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l755_ee96717f92_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn_chunk_react_mjs_t2p_fn_8995____e802cc8a5a(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5 = False
def fn_chunk_react_mjs_t2p_call_12996____df94d268a5(state, local_t2p_l1141_7fa8b14fcb_0, local_t2p_l1142_1894439895_1, local_t2p_l1143_8eebfb4069_2, local_t2p_l1144_c87b11c899_3, local_t2p_l1145_410750a4d8_4):
    "Generated function: fn_chunk_react_mjs_t2p_call_12996____df94d268a5"
    global _linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5, unit_448534836553, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5:
        from harness._translated.units.apps.web.bootstrap.chunk_react_54f301d2cb.functions import part_5 as unit_448534836553
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_mjs_t2p_call_12996____df94d268a5 = True
    with state._heap.frame(state, (local_t2p_l1141_7fa8b14fcb_0, local_t2p_l1142_1894439895_1, local_t2p_l1143_8eebfb4069_2, local_t2p_l1144_c87b11c899_3, local_t2p_l1145_410750a4d8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1141_7fa8b14fcb_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1145_410750a4d8_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1142_1894439895_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1143_8eebfb4069_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l1144_c87b11c899_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1145_410750a4d8_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1145_410750a4d8_4.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(1.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l1145_410750a4d8_4.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(2.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_448534836553.fn_chunk_react_mjs_t2p_fn_12996____efc67562a3(state, value_7, value_9, value_11, value_13, value_15, value_20, value_25, value_30)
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
