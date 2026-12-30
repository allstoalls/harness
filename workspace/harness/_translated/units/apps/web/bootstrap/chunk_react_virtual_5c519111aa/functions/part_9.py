# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7 = False
def fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7(state, local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7, unit_8ce6fe68a7a5, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_451____88302c32b7 = True
    with state._heap.frame(state, (local_t2p_l64_adcd6ff785_0, local_t2p_l65_f9c133897b_1, local_t2p_l66_5e235f308e_2, local_t2p_l67_c324e1f797_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l64_adcd6ff785_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l65_f9c133897b_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l66_5e235f308e_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(1.0)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l67_c324e1f797_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(2.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_fn_451____baf98cbceb(state, value_6, value_8, value_10, value_12, value_17, value_22, value_27)
                _stmt_stack[-1].append(value_28)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb = False
def fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb(state, local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, local_t2p_l162_8080691cd2_4, local_t2p_l163_2b47db7f96_5, local_t2p_l164_eedf7b2887_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb, unit_232313f05355, unit_4d89f1d7a209, unit_58f9b655bc45, unit_978244ecfe9e, unit_a28d0c353178, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import bitwise_5023304fae as unit_58f9b655bc45
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_30328____38618d86fb = True
    with state._heap.frame(state, (local_t2p_l158_d72a5b5a82_0, local_t2p_l159_6525af1b89_1, local_t2p_l160_dba3228c45_2, local_t2p_l161_56399994a4_3, local_t2p_l162_8080691cd2_4, local_t2p_l163_2b47db7f96_5, local_t2p_l164_eedf7b2887_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("low")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l165_e9f40e69ab_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_12 = local_t2p_l165_e9f40e69ab_10.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = 0.0
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_13, value_16)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_18 = local_t2p_l165_e9f40e69ab_10.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l163_2b47db7f96_5.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("Le")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_21, value_23, value_24)
                        value_26 = value_25
                        value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_28)
                        value_30 = value_29
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    if not value_30:
                        break
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_31 = _Cell("middle")
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(False)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l166_17780fbaaa_33 = _roots.bind(_Cell(value_33))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_35 = _Cell("currentValue")
                                _stmt_stack[-1].append(value_35)
                                value_36 = _Cell(False)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_35, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l167_539316a31d_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l167_539316a31d_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_39 = local_t2p_l166_17780fbaaa_33.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = local_t2p_l165_e9f40e69ab_10.get()
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = local_t2p_l163_2b47db7f96_5.get()
                                _stmt_stack[-1].append(value_45)
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_44, value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = 2.0
                                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_49,))
                                _stmt_stack[-1].append(value_50)
                                value_51 = _Cell(value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_48, value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = 0.0
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_58f9b655bc45.fn_t2p_rt_bitwise_ts_jsBitOr_1703____205d549434(state, value_53, value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_40, value_58)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_60 = local_t2p_l167_539316a31d_37
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = local_t2p_l162_8080691cd2_4.get()
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = local_t2p_l166_17780fbaaa_33.get()
                                _stmt_stack[-1].append(value_64)
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                                _stmt_stack[-1].append(value_66)
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = 2.0
                                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_68,))
                                _stmt_stack[-1].append(value_69)
                                value_70 = _Cell(value_69)
                                _stmt_stack[-1].append(value_70)
                                value_71 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsMultiply_366843____9f5c9ce456(state, value_67, value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_63, value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_61, value_74)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_76 = local_t2p_l167_539316a31d_37
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_77)
                                _stmt_stack[-1].append(value_78)
                                value_79 = _Cell(value_78)
                                _stmt_stack[-1].append(value_79)
                                value_80 = local_t2p_l164_eedf7b2887_6.get()
                                _stmt_stack[-1].append(value_80)
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell("Lt")
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_79, value_81, value_82)
                                value_84 = value_83
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_84,))
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_86)
                                if value_87:
                                    with _roots.heap.statement_context:
                                        def value_88():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_89 = local_t2p_l166_17780fbaaa_33.get()
                                                        _stmt_stack[-1].append(value_89)
                                                        value_90 = _Cell(value_89)
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = _Cell(value_91)
                                                        _stmt_stack[-1].append(value_92)
                                                        value_93 = 1.0
                                                        value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_93,))
                                                        _stmt_stack[-1].append(value_94)
                                                        value_95 = _Cell(value_94)
                                                        _stmt_stack[-1].append(value_95)
                                                        value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_92, value_95)
                                                        _stmt_stack[-1].append(value_96)
                                                        local_t2p_l168_b0cb593167_96 = value_96
                                                        _roots.scopes[-1].append(local_t2p_l168_b0cb593167_96)
                                                    with _roots.heap.statement_context:
                                                        value_98 = local_t2p_l165_e9f40e69ab_10.get()
                                                        _stmt_stack[-1].append(value_98)
                                                        value_99 = _Cell(value_98)
                                                        _stmt_stack[-1].append(value_99)
                                                        value_100 = local_t2p_l168_b0cb593167_96
                                                        value_101 = _Cell(value_100)
                                                        _stmt_stack[-1].append(value_101)
                                                        value_102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_99, value_101)
                                                    value_103 = local_t2p_l168_b0cb593167_96
                                                    value_104 = value_103
                                                value_105 = _roots.keep(value_104)
                                            return value_105
                                        value_106 = _roots.keep(value_88())
                                else:
                                    with _roots.heap.statement_context:
                                        value_107 = local_t2p_l167_539316a31d_37
                                        value_108 = _Cell(value_107)
                                        _stmt_stack[-1].append(value_108)
                                        value_109 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_108)
                                        _stmt_stack[-1].append(value_109)
                                        value_110 = _Cell(value_109)
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = local_t2p_l164_eedf7b2887_6.get()
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = _Cell(value_111)
                                        _stmt_stack[-1].append(value_112)
                                        value_113 = _Cell("Gt")
                                        _stmt_stack[-1].append(value_113)
                                        value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_110, value_112, value_113)
                                        value_115 = value_114
                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                                        _stmt_stack[-1].append(value_116)
                                        value_117 = _Cell(value_116)
                                        _stmt_stack[-1].append(value_117)
                                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                                        if value_118:
                                            def value_119():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_120 = local_t2p_l166_17780fbaaa_33.get()
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell(value_120)
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = _Cell(value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = 1.0
                                                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_124,))
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_123, value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                local_t2p_l169_cfb1510321_127 = value_127
                                                                _roots.scopes[-1].append(local_t2p_l169_cfb1510321_127)
                                                            try:
                                                                value_129 = local_t2p_l169_cfb1510321_127
                                                                local_t2p_l163_2b47db7f96_5.value = value_129
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_130 = local_t2p_l169_cfb1510321_127
                                                            value_131 = value_130
                                                        value_132 = _roots.keep(value_131)
                                            value_119()
                                        else:
                                            def value_133():
                                                _stmt_stack.append([])
                                                try:
                                                    value_134 = local_t2p_l166_17780fbaaa_33.get()
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = _Cell(value_134)
                                                    _stmt_stack[-1].append(value_135)
                                                    value_136 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    _roots.operands[0].append(value_136)
                                                    return (value_136,)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            _forwarded = value_133()
                                            if _forwarded is not None:
                                                return _forwarded[0]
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
            _stmt_stack.append([])
            try:
                value_137 = local_t2p_l165_e9f40e69ab_10.get()
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell(value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = 0.0
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_141,))
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell("Gt")
                _stmt_stack[-1].append(value_144)
                value_145 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_140, value_143, value_144)
                value_146 = value_145
                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_146,))
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_148)
                if value_149:
                    value_151 = local_t2p_l165_e9f40e69ab_10.get()
                    _stmt_stack[-1].append(value_151)
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = 1.0
                    value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_155,))
                    _stmt_stack[-1].append(value_156)
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    value_158 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_154, value_157)
                    _stmt_stack[-1].append(value_158)
                    value_150 = value_158
                else:
                    value_159 = 0.0
                    value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_159,))
                    _stmt_stack[-1].append(value_160)
                    value_150 = value_160
                _roots.operands[0].append(value_150)
                return value_150
            except (_Return, _Thrown) as _stmt_error:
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
                value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_161)
                return value_161
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad = False
def fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad(state, local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3, local_t2p_l200_41909c15b8_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad, unit_232313f05355, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_31620____c2ba43bbad = True
    with state._heap.frame(state, (local_t2p_l196_c7afb23433_0, local_t2p_l197_205f8a75d2_1, local_t2p_l198_da5bf2b888_2, local_t2p_l199_7c77063e68_3, local_t2p_l200_41909c15b8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l200_41909c15b8_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l196_c7afb23433_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("Ge")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_7, value_9, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba = False
def fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba(state, local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, local_t2p_l292_88a9b18506_2, local_t2p_l293_f687b2b006_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba, unit_7ec2e00a4d29, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_2 as unit_7ec2e00a4d29
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_32785___21f6c0f0ba = True
    with state._heap.frame(state, (local_t2p_l290_3751000242_0, local_t2p_l291_5809a249c8_1, local_t2p_l292_88a9b18506_2, local_t2p_l293_f687b2b006_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l293_f687b2b006_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l290_3751000242_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l291_5809a249c8_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l293_f687b2b006_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_7ec2e00a4d29.fn_chunk_react_virtual_mjs_t2p_fn_32785____bdbcf1df0c(state, value_6, value_8, value_10, value_15)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0 = False
def fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0(state, local_t2p_l490_58e23165ad_0, local_t2p_l491_126243e8fb_1, local_t2p_l492_e3178678e3_2, local_t2p_l493_fa8f39ed4f_3, local_t2p_l494_ab787e6efb_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_35318____cfd6c66fd0 = True
    with state._heap.frame(state, (local_t2p_l490_58e23165ad_0, local_t2p_l491_126243e8fb_1, local_t2p_l492_e3178678e3_2, local_t2p_l493_fa8f39ed4f_3, local_t2p_l494_ab787e6efb_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l490_58e23165ad_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l491_126243e8fb_1.get()
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _roots.keep(_Vector([value_15], 1))
                        local_t2p_l495_67f356c5ec_16 = _roots.bind(_Cell(value_16))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = _roots.keep(local_t2p_l495_67f356c5ec_16)
                    value_19 = value_18
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("applyDirectStyles")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_20, value_21, value_22)
                _stmt_stack[-1].append(value_23)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39 = False
def fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39(state, local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39, unit_232313f05355, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_2388____a7f44b3f39 = True
    with state._heap.frame(state, (local_t2p_l755_ee96717f92_0, local_t2p_l756_af3588b420_1, local_t2p_l757_7ae637eae5_2, local_t2p_l758_dbb6fcd482_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("start")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l759_cb36c8a1f3_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = _Cell("len")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l760_affd952862_11 = value_11
                _roots.scopes[-1].append(local_t2p_l760_affd952862_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("arr")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l761_f1fa3d661f_15 = value_15
                _roots.scopes[-1].append(local_t2p_l761_f1fa3d661f_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l759_cb36c8a1f3_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_19 = _Cell("Math")
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(True)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l762_958dc011ef_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l762_958dc011ef_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l762_958dc011ef_21
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = "max"
                        value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_25,))
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_24, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l763_8a8c0ae1d2_28 = value_28
                        _roots.scopes[-1].append(local_t2p_l763_8a8c0ae1d2_28)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l762_958dc011ef_21
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l763_8a8c0ae1d2_28
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_31, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l764_cc48d4c60a_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l764_cc48d4c60a_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = local_t2p_l764_cc48d4c60a_34
                    value_37 = _Cell(value_36)
                    _stmt_stack[-1].append(value_37)
                    value_38 = local_t2p_l762_958dc011ef_21
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l763_8a8c0ae1d2_28
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_42 = local_t2p_l758_dbb6fcd482_3.get()
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell("startIndex")
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_43, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l758_dbb6fcd482_3.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell("overscan")
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_46, value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = 0.0
                            value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_54,))
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _roots.keep(_Vector([value_53, value_56], 2))
                            local_t2p_l765_375e29e749_57 = _roots.bind(_Cell(value_57))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_59 = _roots.keep(local_t2p_l765_375e29e749_57)
                        value_60 = value_59
                    value_61 = _Cell(value_60)
                    _stmt_stack[-1].append(value_61)
                    value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_37, value_39, value_41, value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = value_62
                value_64 = _Cell(value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_64)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_66 = local_t2p_l760_affd952862_11
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_68 = _Cell("Math")
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(True)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l766_b9767ceb6a_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l766_b9767ceb6a_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l766_b9767ceb6a_70
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = "min"
                        value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                        _stmt_stack[-1].append(value_75)
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_73, value_76)
                        _stmt_stack[-1].append(value_77)
                        local_t2p_l767_4e0b331f2b_77 = value_77
                        _roots.scopes[-1].append(local_t2p_l767_4e0b331f2b_77)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_79 = local_t2p_l766_b9767ceb6a_70
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = local_t2p_l767_4e0b331f2b_77
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_80, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l768_78a200b398_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l768_78a200b398_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_85 = local_t2p_l768_78a200b398_83
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = local_t2p_l766_b9767ceb6a_70
                    value_88 = _Cell(value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = local_t2p_l767_4e0b331f2b_77
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_91 = local_t2p_l758_dbb6fcd482_3.get()
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell("endIndex")
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = local_t2p_l758_dbb6fcd482_3.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell("overscan")
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_97, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_95, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l758_dbb6fcd482_3.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell("count")
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = 1.0
                            value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_108,))
                            _stmt_stack[-1].append(value_109)
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_107, value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _roots.keep(_Vector([value_102, value_112], 2))
                            local_t2p_l769_9461ad846f_113 = _roots.bind(_Cell(value_113))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l769_9461ad846f_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_86, value_88, value_90, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                value_121 = local_t2p_l759_cb36c8a1f3_7.get()
                _stmt_stack[-1].append(value_121)
                value_122 = _Cell(value_121)
                _stmt_stack[-1].append(value_122)
                value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_120, value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = 1.0
                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_127,))
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_126, value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_67, value_131)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_133 = local_t2p_l761_f1fa3d661f_15
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell("Array")
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_135, value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_139 = local_t2p_l760_affd952862_11
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = _roots.keep(_Vector([value_142], 1))
                        local_t2p_l770_844ab64cac_143 = _roots.bind(_Cell(value_143))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_145 = _roots.keep(local_t2p_l770_844ab64cac_143)
                    value_146 = value_145
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_138, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_134, value_149)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_151 = _Cell("i")
                        _stmt_stack[-1].append(value_151)
                        value_152 = _Cell(True)
                        _stmt_stack[-1].append(value_152)
                        value_153 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_151, value_152)
                        _stmt_stack[-1].append(value_153)
                        local_t2p_l771_ef86241590_153 = _roots.bind(_Cell(value_153))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_155 = local_t2p_l771_ef86241590_153.get()
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(value_155)
                        _stmt_stack[-1].append(value_156)
                        value_157 = 0.0
                        value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_157,))
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_156, value_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l771_ef86241590_153.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l771_ef86241590_153.value = value_163
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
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
                                value_164 = local_t2p_l771_ef86241590_153.get()
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell(value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = _Cell(value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = local_t2p_l760_affd952862_11
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell("Lt")
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_167, value_171, value_172)
                                value_174 = value_173
                                value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_174,))
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_176)
                                value_178 = value_177
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_178:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_179 = local_t2p_l761_f1fa3d661f_15
                                            value_180 = _Cell(value_179)
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_180)
                                            _stmt_stack[-1].append(value_181)
                                            local_t2p_l772_01e028b4d2_181 = _roots.bind(_Cell(value_181))
                                        with _roots.heap.statement_context:
                                            value_183 = local_t2p_l771_ef86241590_153.get()
                                            _stmt_stack[-1].append(value_183)
                                            value_184 = _Cell(value_183)
                                            _stmt_stack[-1].append(value_184)
                                            value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                                            _stmt_stack[-1].append(value_185)
                                            local_t2p_l773_25a2d54c13_185 = _roots.bind(_Cell(value_185))
                                        def value_187():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_188 = local_t2p_l759_cb36c8a1f3_7.get()
                                                    _stmt_stack[-1].append(value_188)
                                                    value_189 = _Cell(value_188)
                                                    _stmt_stack[-1].append(value_189)
                                                    value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                    _stmt_stack[-1].append(value_190)
                                                    value_191 = _Cell(value_190)
                                                    _stmt_stack[-1].append(value_191)
                                                    value_192 = local_t2p_l771_ef86241590_153.get()
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = _Cell(value_192)
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_191, value_195)
                                                    _stmt_stack[-1].append(value_196)
                                                    local_t2p_l774_f1bfee5ad1_196 = value_196
                                                    _roots.scopes[-1].append(local_t2p_l774_f1bfee5ad1_196)
                                                with _roots.heap.statement_context:
                                                    value_198 = local_t2p_l772_01e028b4d2_181.get()
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _Cell(value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = local_t2p_l773_25a2d54c13_185.get()
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = _Cell(value_200)
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = local_t2p_l774_f1bfee5ad1_196
                                                    value_203 = _Cell(value_202)
                                                    _stmt_stack[-1].append(value_203)
                                                    value_204 = _Cell(True)
                                                    _stmt_stack[-1].append(value_204)
                                                    value_205 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_199, value_201, value_203, value_204)
                                                value_206 = local_t2p_l774_f1bfee5ad1_196
                                                value_207 = value_206
                                            return value_207
                                        value_208 = _roots.keep(value_187())
                                        value_209 = value_208
                                except (_Return, _Thrown) as _stmt_error:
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
                                _stmt_stack.append([])
                                try:
                                    value_210 = local_t2p_l771_ef86241590_153.get()
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = _Cell(value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_211)
                                    _stmt_stack[-1].append(value_212)
                                    local_t2p_l771_ef86241590_153.value = value_212
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                        with _roots.heap.statement_context:
                                            value_213 = local_t2p_l771_ef86241590_153.get()
                                            _stmt_stack[-1].append(value_213)
                                            value_214 = _Cell(value_213)
                                            _stmt_stack[-1].append(value_214)
                                            value_215 = _Cell("i")
                                            _stmt_stack[-1].append(value_215)
                                            value_216 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_214, value_215)
                                            _stmt_stack[-1].append(value_216)
                                            value_217 = _Cell(value_216)
                                            _stmt_stack[-1].append(value_217)
                                            value_218 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_217)
                                            _stmt_stack[-1].append(value_218)
                                            local_t2p_l775_706758f197_218 = value_218
                                            _roots.scopes[-1].append(local_t2p_l775_706758f197_218)
                                        with _roots.heap.statement_context:
                                            value_220 = local_t2p_l775_706758f197_218
                                            value_221 = _Cell(value_220)
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_221, value_222)
                                            _stmt_stack[-1].append(value_223)
                                            local_t2p_l776_8a3d472d54_223 = value_223
                                            _roots.scopes[-1].append(local_t2p_l776_8a3d472d54_223)
                                        with _roots.heap.statement_context:
                                            value_225 = local_t2p_l771_ef86241590_153.get()
                                            _stmt_stack[-1].append(value_225)
                                            value_226 = _Cell(value_225)
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = local_t2p_l776_8a3d472d54_223
                                            value_228 = _Cell(value_227)
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_226, value_228)
                                        value_230 = local_t2p_l775_706758f197_218
                                        value_231 = value_230
                                except (_Return, _Thrown) as _stmt_error:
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
                value_232 = local_t2p_l761_f1fa3d661f_15
                value_233 = _Cell(value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_233)
                _stmt_stack[-1].append(value_234)
                _roots.operands[0].append(value_234)
                return value_234
            except (_Return, _Thrown) as _stmt_error:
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
                value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_235)
                return value_235
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca = False
def fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca(state, local_t2p_l1173_1088a66643_0, local_t2p_l1174_300cd6e339_1, local_t2p_l1175_28e549dce9_2, local_t2p_l1176_0132ea759c_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca, unit_010ddc700f9b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_5711____5f5fb33eca = True
    with state._heap.frame(state, (local_t2p_l1173_1088a66643_0, local_t2p_l1174_300cd6e339_1, local_t2p_l1175_28e549dce9_2, local_t2p_l1176_0132ea759c_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1176_0132ea759c_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1173_1088a66643_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1174_300cd6e339_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1176_0132ea759c_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1176_0132ea759c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1176_0132ea759c_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_fn_5711____facacc8da1(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78 = False
def fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78(state, local_t2p_l1277_94638e1996_0, local_t2p_l1278_68996767a6_1, local_t2p_l1279_3218deda96_2, local_t2p_l1280_d765974cf1_3, local_t2p_l1281_1d37910f04_4, local_t2p_l1282_a3c76ab328_5, local_t2p_l1283_c52587626a_6, local_t2p_l1284_8eb395771a_7, local_t2p_l1285_349f76df3f_8, local_t2p_l1286_6858a65314_9, local_t2p_l1287_6c91ae2312_10, local_t2p_l1288_bb17b16ab2_11, local_t2p_l1289_4acf7b4858_12, local_t2p_l1290_1f4f246d68_13):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78, unit_4029e073410b
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        _linked_fn_chunk_react_virtual_mjs_t2p_call_28660___b651cdec78 = True
    with state._heap.frame(state, (local_t2p_l1277_94638e1996_0, local_t2p_l1278_68996767a6_1, local_t2p_l1279_3218deda96_2, local_t2p_l1280_d765974cf1_3, local_t2p_l1281_1d37910f04_4, local_t2p_l1282_a3c76ab328_5, local_t2p_l1283_c52587626a_6, local_t2p_l1284_8eb395771a_7, local_t2p_l1285_349f76df3f_8, local_t2p_l1286_6858a65314_9, local_t2p_l1287_6c91ae2312_10, local_t2p_l1288_bb17b16ab2_11, local_t2p_l1289_4acf7b4858_12, local_t2p_l1290_1f4f246d68_13,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1277_94638e1996_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1278_68996767a6_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1279_3218deda96_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1280_d765974cf1_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1281_1d37910f04_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1282_a3c76ab328_5.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = local_t2p_l1283_c52587626a_6.get()
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l1284_8eb395771a_7.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l1285_349f76df3f_8.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = local_t2p_l1286_6858a65314_9.get()
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = local_t2p_l1287_6c91ae2312_10.get()
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = local_t2p_l1288_bb17b16ab2_11.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l1289_4acf7b4858_12.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_method_28660_491a441ac7(state, value_16, value_18, value_20, value_22, value_24, value_26, value_28, value_30, value_32, value_34, value_36, value_38, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24 = False
def fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24(state, local_t2p_l1884_e2935acd67_0, local_t2p_l1885_76ecdb8310_1, local_t2p_l1886_7ac3c057ab_2, local_t2p_l1887_e8d24eeff2_3, local_t2p_l1888_4a70e2bfc5_4, local_t2p_l1889_15e4a43fb1_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24 = True
    with state._heap.frame(state, (local_t2p_l1884_e2935acd67_0, local_t2p_l1885_76ecdb8310_1, local_t2p_l1886_7ac3c057ab_2, local_t2p_l1887_e8d24eeff2_3, local_t2p_l1888_4a70e2bfc5_4, local_t2p_l1889_15e4a43fb1_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1884_e2935acd67_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1885_76ecdb8310_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1889_15e4a43fb1_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l1886_7ac3c057ab_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1887_e8d24eeff2_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_10789____19db22a007(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02 = False
def fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02(state, local_t2p_l2713_4d73d1a0a8_0, local_t2p_l2714_5f09b40455_1, local_t2p_l2715_8533fecfc4_2, local_t2p_l2716_054f26c0c1_3, local_t2p_l2717_54581630c9_4, local_t2p_l2718_f163cd2b53_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02, unit_e4a160effbf3
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02 = True
    with state._heap.frame(state, (local_t2p_l2713_4d73d1a0a8_0, local_t2p_l2714_5f09b40455_1, local_t2p_l2715_8533fecfc4_2, local_t2p_l2716_054f26c0c1_3, local_t2p_l2717_54581630c9_4, local_t2p_l2718_f163cd2b53_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2713_4d73d1a0a8_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2714_5f09b40455_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2718_f163cd2b53_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2715_8533fecfc4_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2716_054f26c0c1_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_fn_19351____7b13f43e68(state, value_8, value_10, value_12, value_14, value_16)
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767 = False
def fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767(state, local_t2p_l2758_f5d91774b8_0, local_t2p_l2759_472d1a6e05_1, local_t2p_l2760_3893f0115c_2, local_t2p_l2761_29827b4a27_3, local_t2p_l2762_59a0f9d829_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767, unit_c5fed1039dd5, unit_e42c445a551a
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        _linked_fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767 = True
    with state._heap.frame(state, (local_t2p_l2758_f5d91774b8_0, local_t2p_l2759_472d1a6e05_1, local_t2p_l2760_3893f0115c_2, local_t2p_l2761_29827b4a27_3, local_t2p_l2762_59a0f9d829_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2758_f5d91774b8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2762_59a0f9d829_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2759_472d1a6e05_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2760_3893f0115c_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2762_59a0f9d829_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2762_59a0f9d829_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l2762_59a0f9d829_4.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(2.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = local_t2p_l2762_59a0f9d829_4.get()
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(3.0)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l2762_59a0f9d829_4.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(4.0)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_fn_19709____e4eab5006f(state, value_7, value_9, value_11, value_13, value_18, value_23, value_28, value_33, value_38)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb = False
def fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb(state, local_t2p_l2839_c79ffa820d_0, local_t2p_l2840_81ff64ef66_1, local_t2p_l2841_db0f8ef34d_2, local_t2p_l2842_8fdfd07cf8_3, local_t2p_l2843_3e13e3fdcc_4, local_t2p_l2844_52f5119ac8_5, local_t2p_l2845_44f7e27253_6):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_20800____77898773cb = True
    with state._heap.frame(state, (local_t2p_l2839_c79ffa820d_0, local_t2p_l2840_81ff64ef66_1, local_t2p_l2841_db0f8ef34d_2, local_t2p_l2842_8fdfd07cf8_3, local_t2p_l2843_3e13e3fdcc_4, local_t2p_l2844_52f5119ac8_5, local_t2p_l2845_44f7e27253_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l2844_52f5119ac8_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("isConnected")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                value_14 = not (value_13)
                value_15 = value_14
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_17)
                if value_18:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_19 = local_t2p_l2840_81ff64ef66_1.get()
                                _stmt_stack[-1].append(value_19)
                                value_20 = _Cell(value_19)
                                _stmt_stack[-1].append(value_20)
                                value_21 = _Cell("observer")
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l2846_5d05969dbe_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2846_5d05969dbe_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l2846_5d05969dbe_22
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = "unobserve"
                                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_26,))
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_25, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l2847_1a874daf27_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l2847_1a874daf27_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l2846_5d05969dbe_22
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = local_t2p_l2847_1a874daf27_29
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_32, value_34)
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l2848_528ff7f745_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l2848_528ff7f745_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l2848_528ff7f745_35
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l2846_5d05969dbe_22
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l2847_1a874daf27_29
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            with _roots.heap.scope_context:
                                try:
                                    value_43 = local_t2p_l2844_52f5119ac8_5.get()
                                    value_44 = _Cell(value_43)
                                    value_45 = _Vector([value_44], 1)
                                    local_t2p_l2849_08d6962231_45 = _roots.bind(_Cell(value_45))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_47 = _roots.keep(local_t2p_l2849_08d6962231_45)
                                value_48 = value_47
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_38, value_40, value_42, value_49)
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
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_52 = local_t2p_l2840_81ff64ef66_1.get()
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell(value_52)
                                _stmt_stack[-1].append(value_53)
                                value_54 = _Cell("elementsCache")
                                _stmt_stack[-1].append(value_54)
                                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                                _stmt_stack[-1].append(value_55)
                                local_t2p_l2850_d0c9530586_55 = value_55
                                _roots.scopes[-1].append(local_t2p_l2850_d0c9530586_55)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_57 = local_t2p_l2850_d0c9530586_55
                                value_58 = _Cell(value_57)
                                _stmt_stack[-1].append(value_58)
                                value_59 = "delete"
                                value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                                _stmt_stack[-1].append(value_60)
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_58, value_61)
                                _stmt_stack[-1].append(value_62)
                                local_t2p_l2851_bdb525e834_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l2851_bdb525e834_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_64 = local_t2p_l2850_d0c9530586_55
                                value_65 = _Cell(value_64)
                                _stmt_stack[-1].append(value_65)
                                value_66 = local_t2p_l2851_bdb525e834_62
                                value_67 = _Cell(value_66)
                                _stmt_stack[-1].append(value_67)
                                value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_65, value_67)
                                _stmt_stack[-1].append(value_68)
                                local_t2p_l2852_530140f03a_68 = value_68
                                _roots.scopes[-1].append(local_t2p_l2852_530140f03a_68)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_70 = local_t2p_l2852_530140f03a_68
                            value_71 = _Cell(value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = local_t2p_l2850_d0c9530586_55
                            value_73 = _Cell(value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = local_t2p_l2851_bdb525e834_62
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            with _roots.heap.scope_context:
                                try:
                                    value_76 = local_t2p_l2845_44f7e27253_6.get()
                                    value_77 = _Cell(value_76)
                                    value_78 = _Vector([value_77], 1)
                                    local_t2p_l2853_07ca7b0b3b_78 = _roots.bind(_Cell(value_78))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_80 = _roots.keep(local_t2p_l2853_07ca7b0b3b_78)
                                value_81 = value_80
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_71, value_73, value_75, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = value_83
                    except (_Return, _Thrown) as _stmt_error:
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
            try:
                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_85)
                return value_85
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9 = False
def fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9(state, local_t2p_l3026_e39d08cf0f_0, local_t2p_l3027_adbab67ac9_1, local_t2p_l3028_59a09373aa_2, local_t2p_l3029_6d57fe5591_3, local_t2p_l3030_d0d8ab9b7d_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9, unit_73e301235121, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_22999____b66c4599a9 = True
    with state._heap.frame(state, (local_t2p_l3026_e39d08cf0f_0, local_t2p_l3027_adbab67ac9_1, local_t2p_l3028_59a09373aa_2, local_t2p_l3029_6d57fe5591_3, local_t2p_l3030_d0d8ab9b7d_4,)) as _roots:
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
                                value_6 = local_t2p_l3027_adbab67ac9_1.get()
                                local_t2p_l3031_e3ebc8b0f0_6 = value_6
                                _roots.scopes[-1].append(local_t2p_l3031_e3ebc8b0f0_6)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_8 = local_t2p_l3031_e3ebc8b0f0_6
                                value_9 = _Cell(value_8)
                                _stmt_stack[-1].append(value_9)
                                value_10 = "getVirtualIndexes"
                                value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                                _stmt_stack[-1].append(value_11)
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                                _stmt_stack[-1].append(value_13)
                                local_t2p_l3032_3e7ef5a2b5_13 = value_13
                                _roots.scopes[-1].append(local_t2p_l3032_3e7ef5a2b5_13)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_15 = local_t2p_l3031_e3ebc8b0f0_6
                                value_16 = _Cell(value_15)
                                _stmt_stack[-1].append(value_16)
                                value_17 = local_t2p_l3032_3e7ef5a2b5_13
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                                _stmt_stack[-1].append(value_19)
                                local_t2p_l3033_914104506e_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l3033_914104506e_19)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_21 = local_t2p_l3033_914104506e_19
                            value_22 = _Cell(value_21)
                            _stmt_stack[-1].append(value_22)
                            value_23 = local_t2p_l3031_e3ebc8b0f0_6
                            value_24 = _Cell(value_23)
                            _stmt_stack[-1].append(value_24)
                            value_25 = local_t2p_l3032_3e7ef5a2b5_13
                            value_26 = _Cell(value_25)
                            _stmt_stack[-1].append(value_26)
                            with _roots.heap.scope_context:
                                try:
                                    value_27 = _Vector([], 0)
                                    local_t2p_l3034_9f4bb6f805_27 = _roots.bind(_Cell(value_27))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_29 = _roots.keep(local_t2p_l3034_9f4bb6f805_27)
                                value_30 = value_29
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = value_32
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        with _roots.heap.scope_context:
                            try:
                                value_35 = local_t2p_l3027_adbab67ac9_1.get()
                                local_t2p_l3035_32874fe6b3_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l3035_32874fe6b3_35)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_37 = local_t2p_l3035_32874fe6b3_35
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = "getMeasurements"
                                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                                _stmt_stack[-1].append(value_40)
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_38, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l3036_ba51f21126_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l3036_ba51f21126_42)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_44 = local_t2p_l3035_32874fe6b3_35
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = local_t2p_l3036_ba51f21126_42
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_45, value_47)
                                _stmt_stack[-1].append(value_48)
                                local_t2p_l3037_3ccd2fb82a_48 = value_48
                                _roots.scopes[-1].append(local_t2p_l3037_3ccd2fb82a_48)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_50 = local_t2p_l3037_3ccd2fb82a_48
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = local_t2p_l3035_32874fe6b3_35
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l3036_ba51f21126_42
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            with _roots.heap.scope_context:
                                try:
                                    value_56 = _Vector([], 0)
                                    local_t2p_l3038_c15ea71d55_56 = _roots.bind(_Cell(value_56))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_58 = _roots.keep(local_t2p_l3038_c15ea71d55_56)
                                value_59 = value_58
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_51, value_53, value_55, value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = value_61
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _roots.keep(_Vector([value_34, value_63], 2))
                        local_t2p_l3039_8ad486381d_64 = _roots.bind(_Cell(value_64))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_66 = _roots.keep(local_t2p_l3039_8ad486381d_64)
                    value_67 = value_66
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_68)
                _stmt_stack[-1].append(value_69)
                _roots.operands[0].append(value_69)
                return value_69
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e = False
def fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e(state, local_t2p_l3124_e78ff10980_0, local_t2p_l3125_a94cffe735_1, local_t2p_l3126_7f01332f94_2, local_t2p_l3127_07d2b2bf3b_3, local_t2p_l3128_288a314170_4, local_t2p_l3129_0def057774_5, local_t2p_l3130_8f4c83a7d4_6, local_t2p_l3131_e1b3bfe0e1_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e, unit_c5fed1039dd5, unit_e68ed830658d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        _linked_fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e = True
    with state._heap.frame(state, (local_t2p_l3124_e78ff10980_0, local_t2p_l3125_a94cffe735_1, local_t2p_l3126_7f01332f94_2, local_t2p_l3127_07d2b2bf3b_3, local_t2p_l3128_288a314170_4, local_t2p_l3129_0def057774_5, local_t2p_l3130_8f4c83a7d4_6, local_t2p_l3131_e1b3bfe0e1_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3124_e78ff10980_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3125_a94cffe735_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3126_7f01332f94_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3127_07d2b2bf3b_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3131_e1b3bfe0e1_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3128_288a314170_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3129_0def057774_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3131_e1b3bfe0e1_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_fn_23308____370fba7b46(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3 = False
def fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3(state, local_t2p_l3194_6a413ece88_0, local_t2p_l3195_833c4616c9_1, local_t2p_l3196_207b7dbd25_2, local_t2p_l3197_f2851362a1_3, local_t2p_l3198_29602ec731_4, local_t2p_l3199_0194c6e4d2_5):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3, unit_232313f05355, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24296____44d05bb2b3 = True
    with state._heap.frame(state, (local_t2p_l3194_6a413ece88_0, local_t2p_l3195_833c4616c9_1, local_t2p_l3196_207b7dbd25_2, local_t2p_l3197_f2851362a1_3, local_t2p_l3198_29602ec731_4, local_t2p_l3199_0194c6e4d2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l3199_0194c6e4d2_5.get()
                        local_t2p_l3200_6ee2bbf2f7_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l3200_6ee2bbf2f7_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l3200_6ee2bbf2f7_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        value_13 = local_t2p_l3195_833c4616c9_1.get()
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell("options")
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell("scrollEndThreshold")
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                        _stmt_stack[-1].append(value_19)
                        value_12 = value_19
                    else:
                        value_20 = local_t2p_l3200_6ee2bbf2f7_7
                        value_12 = value_20
                    value_21 = _roots.keep(value_12)
                local_t2p_l3201_5907389f62_21 = value_21
                _roots.scopes[-1].append(local_t2p_l3201_5907389f62_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_23 = local_t2p_l3195_833c4616c9_1.get()
                        local_t2p_l3202_703f550d76_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l3202_703f550d76_23)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_25 = local_t2p_l3202_703f550d76_23
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = "getDistanceFromEnd"
                        value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_26, value_29)
                        _stmt_stack[-1].append(value_30)
                        local_t2p_l3203_dc7cdf746b_30 = value_30
                        _roots.scopes[-1].append(local_t2p_l3203_dc7cdf746b_30)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l3202_703f550d76_23
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l3203_dc7cdf746b_30
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_33, value_35)
                        _stmt_stack[-1].append(value_36)
                        local_t2p_l3204_6d3c2657b4_36 = value_36
                        _roots.scopes[-1].append(local_t2p_l3204_6d3c2657b4_36)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = local_t2p_l3204_6d3c2657b4_36
                    value_39 = _Cell(value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = local_t2p_l3202_703f550d76_23
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l3203_dc7cdf746b_30
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    with _roots.heap.scope_context:
                        try:
                            value_44 = _Vector([], 0)
                            local_t2p_l3205_57510d8be1_44 = _roots.bind(_Cell(value_44))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_46 = _roots.keep(local_t2p_l3205_57510d8be1_44)
                        value_47 = value_46
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_39, value_41, value_43, value_48)
                    _stmt_stack[-1].append(value_49)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = local_t2p_l3201_5907389f62_21
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("Le")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_51, value_53, value_54)
                value_56 = value_55
                value_57 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_56,))
                _stmt_stack[-1].append(value_57)
                _roots.operands[0].append(value_57)
                return value_57
            except (_Return, _Thrown) as _stmt_error:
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
                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_58)
                return value_58
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6 = False
def fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6(state, local_t2p_l3212_dd6f0d125a_0, local_t2p_l3213_eb12f73439_1, local_t2p_l3214_48984233a4_2, local_t2p_l3215_10d0d0a9c3_3, local_t2p_l3216_bc47124302_4, local_t2p_l3217_77cf40e605_5, local_t2p_l3218_b80922c4e0_6, local_t2p_l3219_aebbd56fb5_7):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6, unit_232313f05355, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_24414____11ea668dc6 = True
    with state._heap.frame(state, (local_t2p_l3212_dd6f0d125a_0, local_t2p_l3213_eb12f73439_1, local_t2p_l3214_48984233a4_2, local_t2p_l3215_10d0d0a9c3_3, local_t2p_l3216_bc47124302_4, local_t2p_l3217_77cf40e605_5, local_t2p_l3218_b80922c4e0_6, local_t2p_l3219_aebbd56fb5_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l3219_aebbd56fb5_7.get()
                        local_t2p_l3220_2dd9b2a8c0_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l3220_2dd9b2a8c0_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l3220_2dd9b2a8c0_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        value_15 = 0.0
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_14 = value_16
                    else:
                        value_17 = local_t2p_l3220_2dd9b2a8c0_9
                        value_14 = value_17
                    value_18 = _roots.keep(value_14)
                local_t2p_l3221_3c150a60c9_18 = value_18
                _roots.scopes[-1].append(local_t2p_l3221_3c150a60c9_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_20 = _Cell("size")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l3222_cfa87a9e7e_22 = _roots.bind(_Cell(value_22))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("scrollOffset")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l3223_9d685d90fa_26 = value_26
                _roots.scopes[-1].append(local_t2p_l3223_9d685d90fa_26)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("maxOffset")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l3224_f2e56703c3_30 = value_30
                _roots.scopes[-1].append(local_t2p_l3224_f2e56703c3_30)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = local_t2p_l3213_eb12f73439_1.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell("scrollElement")
                _stmt_stack[-1].append(value_34)
                value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_36)
                value_38 = not (value_37)
                value_39 = value_38
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_41)
                if value_42:
                    try:
                        value_43 = 0.0
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_43,))
                        _roots.operands[0].append(value_44)
                        return value_44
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
                value_45 = local_t2p_l3222_cfa87a9e7e_22.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = local_t2p_l3213_eb12f73439_1.get()
                        local_t2p_l3225_46a14e70c9_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l3225_46a14e70c9_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l3225_46a14e70c9_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "getSize"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l3226_5037ae6c20_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l3226_5037ae6c20_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l3225_46a14e70c9_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l3226_5037ae6c20_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l3227_038c017f9f_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l3227_038c017f9f_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l3227_038c017f9f_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l3225_46a14e70c9_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l3226_5037ae6c20_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = _Vector([], 0)
                            local_t2p_l3228_178f1589fd_68 = _roots.bind(_Cell(value_68))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_70 = _roots.keep(local_t2p_l3228_178f1589fd_68)
                        value_71 = value_70
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_72)
                    _stmt_stack[-1].append(value_73)
                    value_74 = value_73
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_75)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_77 = local_t2p_l3223_9d685d90fa_26
                value_78 = _Cell(value_77)
                _stmt_stack[-1].append(value_78)
                with _roots.heap.scope_context:
                    try:
                        value_79 = local_t2p_l3213_eb12f73439_1.get()
                        local_t2p_l3229_37f4c55120_79 = value_79
                        _roots.scopes[-1].append(local_t2p_l3229_37f4c55120_79)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_81 = local_t2p_l3229_37f4c55120_79
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = "getScrollOffset"
                        value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_82, value_85)
                        _stmt_stack[-1].append(value_86)
                        local_t2p_l3230_face99d4a9_86 = value_86
                        _roots.scopes[-1].append(local_t2p_l3230_face99d4a9_86)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_88 = local_t2p_l3229_37f4c55120_79
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = local_t2p_l3230_face99d4a9_86
                        value_91 = _Cell(value_90)
                        _stmt_stack[-1].append(value_91)
                        value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_89, value_91)
                        _stmt_stack[-1].append(value_92)
                        local_t2p_l3231_c7aa039632_92 = value_92
                        _roots.scopes[-1].append(local_t2p_l3231_c7aa039632_92)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_94 = local_t2p_l3231_c7aa039632_92
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    value_96 = local_t2p_l3229_37f4c55120_79
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = local_t2p_l3230_face99d4a9_86
                    value_99 = _Cell(value_98)
                    _stmt_stack[-1].append(value_99)
                    with _roots.heap.scope_context:
                        try:
                            value_100 = _Vector([], 0)
                            local_t2p_l3232_9ee610461c_100 = _roots.bind(_Cell(value_100))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l3232_9ee610461c_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_95, value_97, value_99, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_78, value_107)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_109 = local_t2p_l3218_b80922c4e0_6.get()
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell(value_109)
                _stmt_stack[-1].append(value_110)
                value_111 = "auto"
                value_112 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_111,))
                _stmt_stack[-1].append(value_112)
                value_113 = _Cell(value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_110, value_113)
                value_115 = value_114
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_115,))
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                if value_118:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_119 = local_t2p_l3217_77cf40e605_5.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = local_t2p_l3223_9d685d90fa_26
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell(value_123)
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l3222_cfa87a9e7e_22.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_124, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = _Cell("Ge")
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_120, value_130, value_131)
                                    value_133 = value_132
                                    value_134 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_133,))
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_135)
                                    if value_136:
                                        value_138 = "end"
                                        value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_138,))
                                        _stmt_stack[-1].append(value_139)
                                        value_137 = value_139
                                    else:
                                        value_140 = "start"
                                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                                        _stmt_stack[-1].append(value_141)
                                        value_137 = value_141
                                    local_t2p_l3233_dadc03ec19_141 = value_137
                                    _roots.scopes[-1].append(local_t2p_l3233_dadc03ec19_141)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_143 = local_t2p_l3233_dadc03ec19_141
                                    local_t2p_l3218_b80922c4e0_6.value = value_143
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_144 = local_t2p_l3233_dadc03ec19_141
                                value_145 = value_144
                            value_146 = _roots.keep(value_145)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_147 = local_t2p_l3218_b80922c4e0_6.get()
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = "center"
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_148, value_151)
                value_153 = value_152
                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_153,))
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_155)
                if value_156:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            with _roots.heap.scope_context:
                                try:
                                    value_157 = local_t2p_l3217_77cf40e605_5.get()
                                    local_t2p_l3234_0d7bef37b3_157 = value_157
                                    _roots.scopes[-1].append(local_t2p_l3234_0d7bef37b3_157)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_159 = local_t2p_l3234_0d7bef37b3_157
                                        value_160 = _Cell(value_159)
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = local_t2p_l3221_3c150a60c9_18
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = local_t2p_l3222_cfa87a9e7e_22.get()
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                                        _stmt_stack[-1].append(value_165)
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        value_167 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_162, value_166)
                                        _stmt_stack[-1].append(value_167)
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = 2.0
                                        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_169,))
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsDivide_367079____e851cd8053(state, value_168, value_171)
                                        _stmt_stack[-1].append(value_172)
                                        value_173 = _Cell(value_172)
                                        _stmt_stack[-1].append(value_173)
                                        value_174 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_160, value_173)
                                        _stmt_stack[-1].append(value_174)
                                        local_t2p_l3235_8ad622198f_174 = value_174
                                        _roots.scopes[-1].append(local_t2p_l3235_8ad622198f_174)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_176 = local_t2p_l3235_8ad622198f_174
                                        local_t2p_l3217_77cf40e605_5.value = value_176
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_177 = local_t2p_l3235_8ad622198f_174
                                    value_178 = value_177
                                value_179 = _roots.keep(value_178)
                            value_180 = _roots.keep(value_179)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_181 = local_t2p_l3218_b80922c4e0_6.get()
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        value_183 = "end"
                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_182, value_185)
                        value_187 = value_186
                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_189)
                        if value_190:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_191 = local_t2p_l3217_77cf40e605_5.get()
                                            local_t2p_l3236_51ea311a8c_191 = _roots.bind(_Cell(value_191))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_193():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_194 = local_t2p_l3236_51ea311a8c_191.get()
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(value_194)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = local_t2p_l3222_cfa87a9e7e_22.get()
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = _Cell(value_196)
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = _Cell(value_198)
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_195, value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    local_t2p_l3237_7843472b51_200 = value_200
                                                    _roots.scopes[-1].append(local_t2p_l3237_7843472b51_200)
                                                try:
                                                    value_202 = local_t2p_l3237_7843472b51_200
                                                    local_t2p_l3217_77cf40e605_5.value = value_202
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_203 = local_t2p_l3237_7843472b51_200
                                                value_204 = value_203
                                            return value_204
                                        value_205 = _roots.keep(value_193())
                                        value_206 = value_205
                                    value_207 = _roots.keep(value_206)
                            except (_Return, _Thrown) as _stmt_error:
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
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_208 = local_t2p_l3224_f2e56703c3_30
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                with _roots.heap.scope_context:
                    try:
                        value_210 = local_t2p_l3213_eb12f73439_1.get()
                        local_t2p_l3238_a976f5c348_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l3238_a976f5c348_210)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_212 = local_t2p_l3238_a976f5c348_210
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = "getMaxScrollOffset"
                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_213, value_216)
                        _stmt_stack[-1].append(value_217)
                        local_t2p_l3239_84e9b8a2b7_217 = value_217
                        _roots.scopes[-1].append(local_t2p_l3239_84e9b8a2b7_217)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_219 = local_t2p_l3238_a976f5c348_210
                        value_220 = _Cell(value_219)
                        _stmt_stack[-1].append(value_220)
                        value_221 = local_t2p_l3239_84e9b8a2b7_217
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_220, value_222)
                        _stmt_stack[-1].append(value_223)
                        local_t2p_l3240_5ba4a7421c_223 = value_223
                        _roots.scopes[-1].append(local_t2p_l3240_5ba4a7421c_223)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_225 = local_t2p_l3240_5ba4a7421c_223
                    value_226 = _Cell(value_225)
                    _stmt_stack[-1].append(value_226)
                    value_227 = local_t2p_l3238_a976f5c348_210
                    value_228 = _Cell(value_227)
                    _stmt_stack[-1].append(value_228)
                    value_229 = local_t2p_l3239_84e9b8a2b7_217
                    value_230 = _Cell(value_229)
                    _stmt_stack[-1].append(value_230)
                    with _roots.heap.scope_context:
                        try:
                            value_231 = _Vector([], 0)
                            local_t2p_l3241_7e66dcc557_231 = _roots.bind(_Cell(value_231))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_233 = _roots.keep(local_t2p_l3241_7e66dcc557_231)
                        value_234 = value_233
                    value_235 = _Cell(value_234)
                    _stmt_stack[-1].append(value_235)
                    value_236 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_226, value_228, value_230, value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = value_236
                value_238 = _Cell(value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_209, value_238)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_240 = _Cell("Math")
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell(True)
                        _stmt_stack[-1].append(value_241)
                        value_242 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_240, value_241)
                        _stmt_stack[-1].append(value_242)
                        local_t2p_l3242_1bd6788164_242 = value_242
                        _roots.scopes[-1].append(local_t2p_l3242_1bd6788164_242)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_244 = local_t2p_l3242_1bd6788164_242
                        value_245 = _Cell(value_244)
                        _stmt_stack[-1].append(value_245)
                        value_246 = "max"
                        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell(value_247)
                        _stmt_stack[-1].append(value_248)
                        value_249 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_245, value_248)
                        _stmt_stack[-1].append(value_249)
                        local_t2p_l3243_a3f2d213e8_249 = value_249
                        _roots.scopes[-1].append(local_t2p_l3243_a3f2d213e8_249)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_251 = local_t2p_l3242_1bd6788164_242
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = local_t2p_l3243_a3f2d213e8_249
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_252, value_254)
                        _stmt_stack[-1].append(value_255)
                        local_t2p_l3244_26532435f3_255 = value_255
                        _roots.scopes[-1].append(local_t2p_l3244_26532435f3_255)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_257 = local_t2p_l3244_26532435f3_255
                    value_258 = _Cell(value_257)
                    _stmt_stack[-1].append(value_258)
                    value_259 = local_t2p_l3242_1bd6788164_242
                    value_260 = _Cell(value_259)
                    _stmt_stack[-1].append(value_260)
                    value_261 = local_t2p_l3243_a3f2d213e8_249
                    value_262 = _Cell(value_261)
                    _stmt_stack[-1].append(value_262)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_263 = _Cell("Math")
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(True)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_263, value_264)
                                    _stmt_stack[-1].append(value_265)
                                    local_t2p_l3245_dbf40dde5a_265 = value_265
                                    _roots.scopes[-1].append(local_t2p_l3245_dbf40dde5a_265)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_267 = local_t2p_l3245_dbf40dde5a_265
                                    value_268 = _Cell(value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = "min"
                                    value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = _Cell(value_270)
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_268, value_271)
                                    _stmt_stack[-1].append(value_272)
                                    local_t2p_l3246_930081bc08_272 = value_272
                                    _roots.scopes[-1].append(local_t2p_l3246_930081bc08_272)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_274 = local_t2p_l3245_dbf40dde5a_265
                                    value_275 = _Cell(value_274)
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = local_t2p_l3246_930081bc08_272
                                    value_277 = _Cell(value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_275, value_277)
                                    _stmt_stack[-1].append(value_278)
                                    local_t2p_l3247_7657c92deb_278 = value_278
                                    _roots.scopes[-1].append(local_t2p_l3247_7657c92deb_278)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_280 = local_t2p_l3247_7657c92deb_278
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = local_t2p_l3245_dbf40dde5a_265
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = local_t2p_l3246_930081bc08_272
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_286 = local_t2p_l3224_f2e56703c3_30
                                        value_287 = _Cell(value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = _Cell(value_288)
                                        _stmt_stack[-1].append(value_289)
                                        value_290 = local_t2p_l3217_77cf40e605_5.get()
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = _Cell(value_290)
                                        _stmt_stack[-1].append(value_291)
                                        value_292 = _roots.keep(_Vector([value_289, value_291], 2))
                                        local_t2p_l3248_bc24b03d78_292 = _roots.bind(_Cell(value_292))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_294 = _roots.keep(local_t2p_l3248_bc24b03d78_292)
                                    value_295 = value_294
                                value_296 = _Cell(value_295)
                                _stmt_stack[-1].append(value_296)
                                value_297 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_281, value_283, value_285, value_296)
                                _stmt_stack[-1].append(value_297)
                                value_298 = value_297
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = 0.0
                            value_301 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_300,))
                            _stmt_stack[-1].append(value_301)
                            value_302 = _Cell(value_301)
                            _stmt_stack[-1].append(value_302)
                            value_303 = _roots.keep(_Vector([value_299, value_302], 2))
                            local_t2p_l3249_def8bdce5f_303 = _roots.bind(_Cell(value_303))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_305 = _roots.keep(local_t2p_l3249_def8bdce5f_303)
                        value_306 = value_305
                    value_307 = _Cell(value_306)
                    _stmt_stack[-1].append(value_307)
                    value_308 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_258, value_260, value_262, value_307)
                    _stmt_stack[-1].append(value_308)
                    value_309 = value_308
                _roots.operands[0].append(value_309)
                return value_309
            except (_Return, _Thrown) as _stmt_error:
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
                value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_310)
                return value_310
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf = False
def fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf(state, local_t2p_l3503_b2e1ac67d3_0, local_t2p_l3504_3c974b26ad_1, local_t2p_l3505_0ef5cbbeff_2, local_t2p_l3506_929d39f650_3, local_t2p_l3507_bf992c9323_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf, unit_4029e073410b, unit_c5fed1039dd5
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn_chunk_react_virtual_mjs_t2p_call_27325___76f62922cf = True
    with state._heap.frame(state, (local_t2p_l3503_b2e1ac67d3_0, local_t2p_l3504_3c974b26ad_1, local_t2p_l3505_0ef5cbbeff_2, local_t2p_l3506_929d39f650_3, local_t2p_l3507_bf992c9323_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3503_b2e1ac67d3_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3507_bf992c9323_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3504_3c974b26ad_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3505_0ef5cbbeff_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3507_bf992c9323_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_fn_27325____af943859f9(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353 = False
def fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353(state, local_t2p_l3662_61f7a59b07_0, local_t2p_l3663_d4fa74798b_1, local_t2p_l3664_a724dc8c4a_2, local_t2p_l3665_f8ee80272b_3, local_t2p_l3666_d766a83b77_4, local_t2p_l3667_cfeaf7a61b_5, local_t2p_l3668_17c4249efd_6, local_t2p_l3669_28d9a25999_7, local_t2p_l3670_662bef432c_8, local_t2p_l3671_de64281709_9, local_t2p_l3672_feb43a1c7b_10, local_t2p_l3673_2db817e351_11, local_t2p_l3674_1a2dc82137_12, local_t2p_l3675_fade0ef370_13, local_t2p_l3676_b0de08b962_14):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353"
    global _linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353, unit_010ddc700f9b, unit_232313f05355, unit_3d0c4d3b503e, unit_4029e073410b, unit_408a44ecdc23, unit_4b904c3060f4, unit_4d89f1d7a209, unit_4e31027b0653, unit_73e301235121, unit_7b3fe7ddb961, unit_8ce6fe68a7a5, unit_8e3a9c397fa9, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_9e9201baafa1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_aeda36f2ade4, unit_b7330de0a65b, unit_d79bc5f7d0bd, unit_e42c445a551a, unit_e4a160effbf3, unit_e68ed830658d, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f5afe0c4ff8d
    if not _linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_1 as unit_010ddc700f9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_f as unit_4029e073410b
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_4 as unit_408a44ecdc23
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_0 as unit_4b904c3060f4
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_d as unit_4e31027b0653
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_8 as unit_8ce6fe68a7a5
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_6 as unit_8e3a9c397fa9
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_3 as unit_aeda36f2ade4
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_c as unit_b7330de0a65b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_b as unit_e42c445a551a
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_a as unit_e4a160effbf3
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_e as unit_e68ed830658d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_5 as unit_f5afe0c4ff8d
        _linked_fn_chunk_react_virtual_mjs_t2p_ctor_6016____d873c2d353 = True
    with state._heap.frame(state, (local_t2p_l3662_61f7a59b07_0, local_t2p_l3663_d4fa74798b_1, local_t2p_l3664_a724dc8c4a_2, local_t2p_l3665_f8ee80272b_3, local_t2p_l3666_d766a83b77_4, local_t2p_l3667_cfeaf7a61b_5, local_t2p_l3668_17c4249efd_6, local_t2p_l3669_28d9a25999_7, local_t2p_l3670_662bef432c_8, local_t2p_l3671_de64281709_9, local_t2p_l3672_feb43a1c7b_10, local_t2p_l3673_2db817e351_11, local_t2p_l3674_1a2dc82137_12, local_t2p_l3675_fade0ef370_13, local_t2p_l3676_b0de08b962_14,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_16 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3677_cc2af31005_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l3677_cc2af31005_16)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_18 = "unsubs"
                        value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                        local_t2p_l3678_ef54f503e0_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3678_ef54f503e0_19)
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
                                    value_21 = _Vector([], 0)
                                    local_t2p_l3679_fe9c90829c_21 = _roots.bind(_Cell(value_21))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_23 = _roots.keep(local_t2p_l3679_fe9c90829c_21)
                                value_24 = value_23
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_25)
                            _stmt_stack[-1].append(value_26)
                            local_t2p_l3680_bf2fc2cf3b_26 = value_26
                            _roots.scopes[-1].append(local_t2p_l3680_bf2fc2cf3b_26)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_28 = local_t2p_l3677_cc2af31005_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l3678_ef54f503e0_19
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = local_t2p_l3680_bf2fc2cf3b_26
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(True)
                            _stmt_stack[-1].append(value_34)
                            value_35 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_29, value_31, value_33, value_34)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = local_t2p_l3680_bf2fc2cf3b_26
                        value_37 = value_36
                    value_38 = _roots.keep(value_37)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_39 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3681_bc52da312e_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l3681_bc52da312e_39)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_41 = "scrollElement"
                        value_42 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_41,))
                        local_t2p_l3682_8d0b11c933_42 = value_42
                        _roots.scopes[-1].append(local_t2p_l3682_8d0b11c933_42)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3683_b82c385235_44 = value_44
                            _roots.scopes[-1].append(local_t2p_l3683_b82c385235_44)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l3681_bc52da312e_39
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l3682_8d0b11c933_42
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = local_t2p_l3683_b82c385235_44
                            value_51 = _Cell(value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(True)
                            _stmt_stack[-1].append(value_52)
                            value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_47, value_49, value_51, value_52)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = local_t2p_l3683_b82c385235_44
                        value_55 = value_54
                    value_56 = _roots.keep(value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_57 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3684_4cc038cb64_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l3684_4cc038cb64_57)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_59 = "targetWindow"
                        value_60 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_59,))
                        local_t2p_l3685_ddfc131af5_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l3685_ddfc131af5_60)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3686_d5620d9a93_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l3686_d5620d9a93_62)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l3684_4cc038cb64_57
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l3685_ddfc131af5_60
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l3686_d5620d9a93_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_65, value_67, value_69, value_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = local_t2p_l3686_d5620d9a93_62
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_75 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3687_2ba5ad0a65_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l3687_2ba5ad0a65_75)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_77 = "isScrolling"
                        value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                        local_t2p_l3688_073cd97c23_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l3688_073cd97c23_78)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_80 = False
                            value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
                            local_t2p_l3689_84e1075ce4_81 = value_81
                            _roots.scopes[-1].append(local_t2p_l3689_84e1075ce4_81)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_83 = local_t2p_l3687_2ba5ad0a65_75
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = local_t2p_l3688_073cd97c23_78
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l3689_84e1075ce4_81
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
                        value_91 = local_t2p_l3689_84e1075ce4_81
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
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_94 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3690_f85fe5c0f9_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l3690_f85fe5c0f9_94)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_96 = "scrollState"
                        value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_96,))
                        local_t2p_l3691_9acec7227e_97 = value_97
                        _roots.scopes[-1].append(local_t2p_l3691_9acec7227e_97)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3692_0d13699563_99 = value_99
                            _roots.scopes[-1].append(local_t2p_l3692_0d13699563_99)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_101 = local_t2p_l3690_f85fe5c0f9_94
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l3691_9acec7227e_97
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = local_t2p_l3692_0d13699563_99
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(True)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_102, value_104, value_106, value_107)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_109 = local_t2p_l3692_0d13699563_99
                        value_110 = value_109
                    value_111 = _roots.keep(value_110)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_112 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3693_7a49d0b60d_112 = value_112
                        _roots.scopes[-1].append(local_t2p_l3693_7a49d0b60d_112)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_114 = "measurementsCache"
                        value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_114,))
                        local_t2p_l3694_e27f55dbb3_115 = value_115
                        _roots.scopes[-1].append(local_t2p_l3694_e27f55dbb3_115)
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
                                    value_117 = _Vector([], 0)
                                    local_t2p_l3695_f68f722cfb_117 = _roots.bind(_Cell(value_117))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_119 = _roots.keep(local_t2p_l3695_f68f722cfb_117)
                                value_120 = value_119
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_121)
                            _stmt_stack[-1].append(value_122)
                            local_t2p_l3696_7c69511e53_122 = value_122
                            _roots.scopes[-1].append(local_t2p_l3696_7c69511e53_122)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_124 = local_t2p_l3693_7a49d0b60d_112
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l3694_e27f55dbb3_115
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l3696_7c69511e53_122
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(True)
                            _stmt_stack[-1].append(value_130)
                            value_131 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_125, value_127, value_129, value_130)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = local_t2p_l3696_7c69511e53_122
                        value_133 = value_132
                    value_134 = _roots.keep(value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_135 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3697_0ed6e7213b_135 = value_135
                        _roots.scopes[-1].append(local_t2p_l3697_0ed6e7213b_135)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_137 = "_flatMeasurements"
                        value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                        local_t2p_l3698_33bfa3e7a8_138 = value_138
                        _roots.scopes[-1].append(local_t2p_l3698_33bfa3e7a8_138)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3699_4656f2df03_140 = value_140
                            _roots.scopes[-1].append(local_t2p_l3699_4656f2df03_140)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_142 = local_t2p_l3697_0ed6e7213b_135
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l3698_33bfa3e7a8_138
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = local_t2p_l3699_4656f2df03_140
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(True)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_143, value_145, value_147, value_148)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_150 = local_t2p_l3699_4656f2df03_140
                        value_151 = value_150
                    value_152 = _roots.keep(value_151)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_153 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3700_01e24e11b6_153 = value_153
                        _roots.scopes[-1].append(local_t2p_l3700_01e24e11b6_153)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_155 = "itemSizeCache"
                        value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                        local_t2p_l3701_cec40bec24_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l3701_cec40bec24_156)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_158 = _Cell("Map")
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell(True)
                            _stmt_stack[-1].append(value_159)
                            value_160 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_158, value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            with _roots.heap.scope_context:
                                try:
                                    value_162 = _Vector([], 0)
                                    local_t2p_l3702_87766ec3db_162 = _roots.bind(_Cell(value_162))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_164 = _roots.keep(local_t2p_l3702_87766ec3db_162)
                                value_165 = value_164
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_161, value_166)
                            _stmt_stack[-1].append(value_167)
                            local_t2p_l3703_e8ba2872d7_167 = value_167
                            _roots.scopes[-1].append(local_t2p_l3703_e8ba2872d7_167)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_169 = local_t2p_l3700_01e24e11b6_153
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = local_t2p_l3701_cec40bec24_156
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = local_t2p_l3703_e8ba2872d7_167
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(True)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_170, value_172, value_174, value_175)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_177 = local_t2p_l3703_e8ba2872d7_167
                        value_178 = value_177
                    value_179 = _roots.keep(value_178)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_180 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3704_39d18b219f_180 = value_180
                        _roots.scopes[-1].append(local_t2p_l3704_39d18b219f_180)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_182 = "itemSizeCacheVersion"
                        value_183 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_182,))
                        local_t2p_l3705_091cac394d_183 = value_183
                        _roots.scopes[-1].append(local_t2p_l3705_091cac394d_183)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_185 = 0.0
                            value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_185,))
                            local_t2p_l3706_1a7809a3b3_186 = value_186
                            _roots.scopes[-1].append(local_t2p_l3706_1a7809a3b3_186)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_188 = local_t2p_l3704_39d18b219f_180
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = local_t2p_l3705_091cac394d_183
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = local_t2p_l3706_1a7809a3b3_186
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(True)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_189, value_191, value_193, value_194)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_196 = local_t2p_l3706_1a7809a3b3_186
                        value_197 = value_196
                    value_198 = _roots.keep(value_197)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_199 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3707_8e6f85028d_199 = value_199
                        _roots.scopes[-1].append(local_t2p_l3707_8e6f85028d_199)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_201 = "laneAssignments"
                        value_202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_201,))
                        local_t2p_l3708_46c61a7bf1_202 = value_202
                        _roots.scopes[-1].append(local_t2p_l3708_46c61a7bf1_202)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_204 = _Cell("Map")
                            _stmt_stack[-1].append(value_204)
                            value_205 = _Cell(True)
                            _stmt_stack[-1].append(value_205)
                            value_206 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_204, value_205)
                            _stmt_stack[-1].append(value_206)
                            value_207 = _Cell(value_206)
                            _stmt_stack[-1].append(value_207)
                            with _roots.heap.scope_context:
                                try:
                                    value_208 = _Vector([], 0)
                                    local_t2p_l3709_2d377a3025_208 = _roots.bind(_Cell(value_208))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_210 = _roots.keep(local_t2p_l3709_2d377a3025_208)
                                value_211 = value_210
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_207, value_212)
                            _stmt_stack[-1].append(value_213)
                            local_t2p_l3710_0ba0b3652c_213 = value_213
                            _roots.scopes[-1].append(local_t2p_l3710_0ba0b3652c_213)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_215 = local_t2p_l3707_8e6f85028d_199
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = local_t2p_l3708_46c61a7bf1_202
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = local_t2p_l3710_0ba0b3652c_213
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(True)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_216, value_218, value_220, value_221)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_223 = local_t2p_l3710_0ba0b3652c_213
                        value_224 = value_223
                    value_225 = _roots.keep(value_224)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_226 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3711_16f2f53b3b_226 = value_226
                        _roots.scopes[-1].append(local_t2p_l3711_16f2f53b3b_226)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_228 = "pendingMin"
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                        local_t2p_l3712_0de46df8c1_229 = value_229
                        _roots.scopes[-1].append(local_t2p_l3712_0de46df8c1_229)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3713_0391face23_231 = value_231
                            _roots.scopes[-1].append(local_t2p_l3713_0391face23_231)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_233 = local_t2p_l3711_16f2f53b3b_226
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = local_t2p_l3712_0de46df8c1_229
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = local_t2p_l3713_0391face23_231
                            value_238 = _Cell(value_237)
                            _stmt_stack[-1].append(value_238)
                            value_239 = _Cell(True)
                            _stmt_stack[-1].append(value_239)
                            value_240 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_234, value_236, value_238, value_239)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_241 = local_t2p_l3713_0391face23_231
                        value_242 = value_241
                    value_243 = _roots.keep(value_242)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_244 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3714_5ff7054921_244 = value_244
                        _roots.scopes[-1].append(local_t2p_l3714_5ff7054921_244)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_246 = "prevLanes"
                        value_247 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_246,))
                        local_t2p_l3715_5d6e6b5bcc_247 = value_247
                        _roots.scopes[-1].append(local_t2p_l3715_5d6e6b5bcc_247)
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
                                    value_249 = 0.0
                                    value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_249,))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_251)
                                value_252 = value_251
                            local_t2p_l3716_368c3678c3_252 = value_252
                            _roots.scopes[-1].append(local_t2p_l3716_368c3678c3_252)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_254 = local_t2p_l3714_5ff7054921_244
                            value_255 = _Cell(value_254)
                            _stmt_stack[-1].append(value_255)
                            value_256 = local_t2p_l3715_5d6e6b5bcc_247
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = local_t2p_l3716_368c3678c3_252
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = _Cell(True)
                            _stmt_stack[-1].append(value_260)
                            value_261 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_255, value_257, value_259, value_260)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_262 = local_t2p_l3716_368c3678c3_252
                        value_263 = value_262
                    value_264 = _roots.keep(value_263)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_265 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3717_99ae79391c_265 = value_265
                        _roots.scopes[-1].append(local_t2p_l3717_99ae79391c_265)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_267 = "lanesChangedFlag"
                        value_268 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_267,))
                        local_t2p_l3718_ae1a8eee94_268 = value_268
                        _roots.scopes[-1].append(local_t2p_l3718_ae1a8eee94_268)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_270 = False
                            value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_270,))
                            local_t2p_l3719_cfd931711f_271 = value_271
                            _roots.scopes[-1].append(local_t2p_l3719_cfd931711f_271)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_273 = local_t2p_l3717_99ae79391c_265
                            value_274 = _Cell(value_273)
                            _stmt_stack[-1].append(value_274)
                            value_275 = local_t2p_l3718_ae1a8eee94_268
                            value_276 = _Cell(value_275)
                            _stmt_stack[-1].append(value_276)
                            value_277 = local_t2p_l3719_cfd931711f_271
                            value_278 = _Cell(value_277)
                            _stmt_stack[-1].append(value_278)
                            value_279 = _Cell(True)
                            _stmt_stack[-1].append(value_279)
                            value_280 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_274, value_276, value_278, value_279)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_281 = local_t2p_l3719_cfd931711f_271
                        value_282 = value_281
                    value_283 = _roots.keep(value_282)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_284 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3720_1b1450e5c8_284 = value_284
                        _roots.scopes[-1].append(local_t2p_l3720_1b1450e5c8_284)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_286 = "lanesSettling"
                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_286,))
                        local_t2p_l3721_142ef24494_287 = value_287
                        _roots.scopes[-1].append(local_t2p_l3721_142ef24494_287)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_289 = False
                            value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_289,))
                            local_t2p_l3722_5c14e8ee6e_290 = value_290
                            _roots.scopes[-1].append(local_t2p_l3722_5c14e8ee6e_290)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_292 = local_t2p_l3720_1b1450e5c8_284
                            value_293 = _Cell(value_292)
                            _stmt_stack[-1].append(value_293)
                            value_294 = local_t2p_l3721_142ef24494_287
                            value_295 = _Cell(value_294)
                            _stmt_stack[-1].append(value_295)
                            value_296 = local_t2p_l3722_5c14e8ee6e_290
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = _Cell(True)
                            _stmt_stack[-1].append(value_298)
                            value_299 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_293, value_295, value_297, value_298)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_300 = local_t2p_l3722_5c14e8ee6e_290
                        value_301 = value_300
                    value_302 = _roots.keep(value_301)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_303 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3723_a1300b7e6f_303 = value_303
                        _roots.scopes[-1].append(local_t2p_l3723_a1300b7e6f_303)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_305 = "pendingScrollAnchor"
                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                        local_t2p_l3724_aeb2fec6c3_306 = value_306
                        _roots.scopes[-1].append(local_t2p_l3724_aeb2fec6c3_306)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3725_272d9ce349_308 = value_308
                            _roots.scopes[-1].append(local_t2p_l3725_272d9ce349_308)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_310 = local_t2p_l3723_a1300b7e6f_303
                            value_311 = _Cell(value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = local_t2p_l3724_aeb2fec6c3_306
                            value_313 = _Cell(value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = local_t2p_l3725_272d9ce349_308
                            value_315 = _Cell(value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = _Cell(True)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_311, value_313, value_315, value_316)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_318 = local_t2p_l3725_272d9ce349_308
                        value_319 = value_318
                    value_320 = _roots.keep(value_319)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_321 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3726_9d3c5b6680_321 = value_321
                        _roots.scopes[-1].append(local_t2p_l3726_9d3c5b6680_321)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_323 = "scrollRect"
                        value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_323,))
                        local_t2p_l3727_18fc6cadb8_324 = value_324
                        _roots.scopes[-1].append(local_t2p_l3727_18fc6cadb8_324)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3728_b228c706fa_326 = value_326
                            _roots.scopes[-1].append(local_t2p_l3728_b228c706fa_326)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_328 = local_t2p_l3726_9d3c5b6680_321
                            value_329 = _Cell(value_328)
                            _stmt_stack[-1].append(value_329)
                            value_330 = local_t2p_l3727_18fc6cadb8_324
                            value_331 = _Cell(value_330)
                            _stmt_stack[-1].append(value_331)
                            value_332 = local_t2p_l3728_b228c706fa_326
                            value_333 = _Cell(value_332)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(True)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_329, value_331, value_333, value_334)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_336 = local_t2p_l3728_b228c706fa_326
                        value_337 = value_336
                    value_338 = _roots.keep(value_337)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_339 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3729_b204ce5382_339 = value_339
                        _roots.scopes[-1].append(local_t2p_l3729_b204ce5382_339)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_341 = "scrollOffset"
                        value_342 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_341,))
                        local_t2p_l3730_b871854fc9_342 = value_342
                        _roots.scopes[-1].append(local_t2p_l3730_b871854fc9_342)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3731_011b67aad9_344 = value_344
                            _roots.scopes[-1].append(local_t2p_l3731_011b67aad9_344)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_346 = local_t2p_l3729_b204ce5382_339
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = local_t2p_l3730_b871854fc9_342
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l3731_011b67aad9_344
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = _Cell(True)
                            _stmt_stack[-1].append(value_352)
                            value_353 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_347, value_349, value_351, value_352)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_354 = local_t2p_l3731_011b67aad9_344
                        value_355 = value_354
                    value_356 = _roots.keep(value_355)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_357 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3732_29d3ada82f_357 = value_357
                        _roots.scopes[-1].append(local_t2p_l3732_29d3ada82f_357)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_359 = "scrollDirection"
                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                        local_t2p_l3733_df4760552a_360 = value_360
                        _roots.scopes[-1].append(local_t2p_l3733_df4760552a_360)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3734_8602a8aa4c_362 = value_362
                            _roots.scopes[-1].append(local_t2p_l3734_8602a8aa4c_362)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_364 = local_t2p_l3732_29d3ada82f_357
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = local_t2p_l3733_df4760552a_360
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = local_t2p_l3734_8602a8aa4c_362
                            value_369 = _Cell(value_368)
                            _stmt_stack[-1].append(value_369)
                            value_370 = _Cell(True)
                            _stmt_stack[-1].append(value_370)
                            value_371 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_365, value_367, value_369, value_370)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_372 = local_t2p_l3734_8602a8aa4c_362
                        value_373 = value_372
                    value_374 = _roots.keep(value_373)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_375 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3735_bda9da213f_375 = value_375
                        _roots.scopes[-1].append(local_t2p_l3735_bda9da213f_375)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_377 = "scrollAdjustments"
                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                        local_t2p_l3736_a08342eca0_378 = value_378
                        _roots.scopes[-1].append(local_t2p_l3736_a08342eca0_378)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_380 = 0.0
                            value_381 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_380,))
                            local_t2p_l3737_8aea0ca378_381 = value_381
                            _roots.scopes[-1].append(local_t2p_l3737_8aea0ca378_381)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_383 = local_t2p_l3735_bda9da213f_375
                            value_384 = _Cell(value_383)
                            _stmt_stack[-1].append(value_384)
                            value_385 = local_t2p_l3736_a08342eca0_378
                            value_386 = _Cell(value_385)
                            _stmt_stack[-1].append(value_386)
                            value_387 = local_t2p_l3737_8aea0ca378_381
                            value_388 = _Cell(value_387)
                            _stmt_stack[-1].append(value_388)
                            value_389 = _Cell(True)
                            _stmt_stack[-1].append(value_389)
                            value_390 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_384, value_386, value_388, value_389)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_391 = local_t2p_l3737_8aea0ca378_381
                        value_392 = value_391
                    value_393 = _roots.keep(value_392)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_394 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3738_09766c7fee_394 = value_394
                        _roots.scopes[-1].append(local_t2p_l3738_09766c7fee_394)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_396 = "_iosDeferredAdjustment"
                        value_397 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_396,))
                        local_t2p_l3739_5e1d4d5410_397 = value_397
                        _roots.scopes[-1].append(local_t2p_l3739_5e1d4d5410_397)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_399 = 0.0
                            value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_399,))
                            local_t2p_l3740_b6cded8b66_400 = value_400
                            _roots.scopes[-1].append(local_t2p_l3740_b6cded8b66_400)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_402 = local_t2p_l3738_09766c7fee_394
                            value_403 = _Cell(value_402)
                            _stmt_stack[-1].append(value_403)
                            value_404 = local_t2p_l3739_5e1d4d5410_397
                            value_405 = _Cell(value_404)
                            _stmt_stack[-1].append(value_405)
                            value_406 = local_t2p_l3740_b6cded8b66_400
                            value_407 = _Cell(value_406)
                            _stmt_stack[-1].append(value_407)
                            value_408 = _Cell(True)
                            _stmt_stack[-1].append(value_408)
                            value_409 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_403, value_405, value_407, value_408)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_410 = local_t2p_l3740_b6cded8b66_400
                        value_411 = value_410
                    value_412 = _roots.keep(value_411)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_413 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3741_df67fc8892_413 = value_413
                        _roots.scopes[-1].append(local_t2p_l3741_df67fc8892_413)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_415 = "_iosTouching"
                        value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_415,))
                        local_t2p_l3742_3b1f60c196_416 = value_416
                        _roots.scopes[-1].append(local_t2p_l3742_3b1f60c196_416)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_418 = False
                            value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_418,))
                            local_t2p_l3743_f95a2ebc6f_419 = value_419
                            _roots.scopes[-1].append(local_t2p_l3743_f95a2ebc6f_419)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_421 = local_t2p_l3741_df67fc8892_413
                            value_422 = _Cell(value_421)
                            _stmt_stack[-1].append(value_422)
                            value_423 = local_t2p_l3742_3b1f60c196_416
                            value_424 = _Cell(value_423)
                            _stmt_stack[-1].append(value_424)
                            value_425 = local_t2p_l3743_f95a2ebc6f_419
                            value_426 = _Cell(value_425)
                            _stmt_stack[-1].append(value_426)
                            value_427 = _Cell(True)
                            _stmt_stack[-1].append(value_427)
                            value_428 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_422, value_424, value_426, value_427)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_429 = local_t2p_l3743_f95a2ebc6f_419
                        value_430 = value_429
                    value_431 = _roots.keep(value_430)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_432 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3744_d36a152cdc_432 = value_432
                        _roots.scopes[-1].append(local_t2p_l3744_d36a152cdc_432)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_434 = "_iosJustTouchEnded"
                        value_435 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_434,))
                        local_t2p_l3745_742bdf7deb_435 = value_435
                        _roots.scopes[-1].append(local_t2p_l3745_742bdf7deb_435)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_437 = False
                            value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_437,))
                            local_t2p_l3746_72f22738e9_438 = value_438
                            _roots.scopes[-1].append(local_t2p_l3746_72f22738e9_438)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_440 = local_t2p_l3744_d36a152cdc_432
                            value_441 = _Cell(value_440)
                            _stmt_stack[-1].append(value_441)
                            value_442 = local_t2p_l3745_742bdf7deb_435
                            value_443 = _Cell(value_442)
                            _stmt_stack[-1].append(value_443)
                            value_444 = local_t2p_l3746_72f22738e9_438
                            value_445 = _Cell(value_444)
                            _stmt_stack[-1].append(value_445)
                            value_446 = _Cell(True)
                            _stmt_stack[-1].append(value_446)
                            value_447 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_441, value_443, value_445, value_446)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_448 = local_t2p_l3746_72f22738e9_438
                        value_449 = value_448
                    value_450 = _roots.keep(value_449)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_451 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3747_6cc147f393_451 = value_451
                        _roots.scopes[-1].append(local_t2p_l3747_6cc147f393_451)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_453 = "_iosTouchEndTimerId"
                        value_454 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_453,))
                        local_t2p_l3748_2ca975e932_454 = value_454
                        _roots.scopes[-1].append(local_t2p_l3748_2ca975e932_454)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_456 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3749_ddf729d1cf_456 = value_456
                            _roots.scopes[-1].append(local_t2p_l3749_ddf729d1cf_456)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_458 = local_t2p_l3747_6cc147f393_451
                            value_459 = _Cell(value_458)
                            _stmt_stack[-1].append(value_459)
                            value_460 = local_t2p_l3748_2ca975e932_454
                            value_461 = _Cell(value_460)
                            _stmt_stack[-1].append(value_461)
                            value_462 = local_t2p_l3749_ddf729d1cf_456
                            value_463 = _Cell(value_462)
                            _stmt_stack[-1].append(value_463)
                            value_464 = _Cell(True)
                            _stmt_stack[-1].append(value_464)
                            value_465 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_459, value_461, value_463, value_464)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_466 = local_t2p_l3749_ddf729d1cf_456
                        value_467 = value_466
                    value_468 = _roots.keep(value_467)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_469 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3750_ca245db5a2_469 = value_469
                        _roots.scopes[-1].append(local_t2p_l3750_ca245db5a2_469)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_471 = "_intendedScrollOffset"
                        value_472 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_471,))
                        local_t2p_l3751_d7472ef9a3_472 = value_472
                        _roots.scopes[-1].append(local_t2p_l3751_d7472ef9a3_472)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_474 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3752_44b396f017_474 = value_474
                            _roots.scopes[-1].append(local_t2p_l3752_44b396f017_474)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_476 = local_t2p_l3750_ca245db5a2_469
                            value_477 = _Cell(value_476)
                            _stmt_stack[-1].append(value_477)
                            value_478 = local_t2p_l3751_d7472ef9a3_472
                            value_479 = _Cell(value_478)
                            _stmt_stack[-1].append(value_479)
                            value_480 = local_t2p_l3752_44b396f017_474
                            value_481 = _Cell(value_480)
                            _stmt_stack[-1].append(value_481)
                            value_482 = _Cell(True)
                            _stmt_stack[-1].append(value_482)
                            value_483 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_477, value_479, value_481, value_482)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_484 = local_t2p_l3752_44b396f017_474
                        value_485 = value_484
                    value_486 = _roots.keep(value_485)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_487 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3753_73125dc865_487 = value_487
                        _roots.scopes[-1].append(local_t2p_l3753_73125dc865_487)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_489 = "elementsCache"
                        value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                        local_t2p_l3754_1cc061d93d_490 = value_490
                        _roots.scopes[-1].append(local_t2p_l3754_1cc061d93d_490)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_492 = _Cell("Map")
                            _stmt_stack[-1].append(value_492)
                            value_493 = _Cell(True)
                            _stmt_stack[-1].append(value_493)
                            value_494 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_492, value_493)
                            _stmt_stack[-1].append(value_494)
                            value_495 = _Cell(value_494)
                            _stmt_stack[-1].append(value_495)
                            with _roots.heap.scope_context:
                                try:
                                    value_496 = _Vector([], 0)
                                    local_t2p_l3755_eeeb5850e9_496 = _roots.bind(_Cell(value_496))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_498 = _roots.keep(local_t2p_l3755_eeeb5850e9_496)
                                value_499 = value_498
                            value_500 = _Cell(value_499)
                            _stmt_stack[-1].append(value_500)
                            value_501 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_495, value_500)
                            _stmt_stack[-1].append(value_501)
                            local_t2p_l3756_84c7eec08c_501 = value_501
                            _roots.scopes[-1].append(local_t2p_l3756_84c7eec08c_501)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_503 = local_t2p_l3753_73125dc865_487
                            value_504 = _Cell(value_503)
                            _stmt_stack[-1].append(value_504)
                            value_505 = local_t2p_l3754_1cc061d93d_490
                            value_506 = _Cell(value_505)
                            _stmt_stack[-1].append(value_506)
                            value_507 = local_t2p_l3756_84c7eec08c_501
                            value_508 = _Cell(value_507)
                            _stmt_stack[-1].append(value_508)
                            value_509 = _Cell(True)
                            _stmt_stack[-1].append(value_509)
                            value_510 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_504, value_506, value_508, value_509)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_511 = local_t2p_l3756_84c7eec08c_501
                        value_512 = value_511
                    value_513 = _roots.keep(value_512)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_514 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3757_2a1483c944_514 = value_514
                        _roots.scopes[-1].append(local_t2p_l3757_2a1483c944_514)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_516 = "now"
                        value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_516,))
                        local_t2p_l3758_ab56c9a8a7_517 = value_517
                        _roots.scopes[-1].append(local_t2p_l3758_ab56c9a8a7_517)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_519 = _Cell("")
                            _stmt_stack[-1].append(value_519)
                            value_520 = _Cell(0.0)
                            _stmt_stack[-1].append(value_520)
                            value_521 = _Cell("()=>{var _a,_b,_c;return((_c=(_b=(_a=this.targetWindow)==null?void 0:_a.performance)==null?void 0:_b.now)==null?void 0:_c.call(_b))??Date.now()}")
                            _stmt_stack[-1].append(value_521)
                            value_522 = _Cell(False)
                            _stmt_stack[-1].append(value_522)
                            value_523 = _Cell(True)
                            _stmt_stack[-1].append(value_523)
                            value_524 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_524)
                            value_525 = _Cell(value_524)
                            _stmt_stack[-1].append(value_525)
                            value_526 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_526)
                            value_527 = _Cell(value_526)
                            _stmt_stack[-1].append(value_527)
                            def value_528(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_529 = capture0.get()
                                    value_530 = _Cell(value_529)
                                    value_531 = capture1.get()
                                    value_532 = _storage._copy_e18b50ad06c684(value_531, True)
                                    value_533 = _Cell(value_532)
                                    return value_528(value_530, value_533)
                                return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_6688____88ec02ebbc), (state, capture0, capture1,))
                            value_534 = _roots.keep(value_528(value_525, value_527))
                            value_535 = _Cell(value_534)
                            _stmt_stack[-1].append(value_535)
                            value_536 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_519, value_520, value_521, value_522, value_523, value_535)
                            _stmt_stack[-1].append(value_536)
                            local_t2p_l3759_f5007a57a2_536 = value_536
                            _roots.scopes[-1].append(local_t2p_l3759_f5007a57a2_536)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_538 = local_t2p_l3757_2a1483c944_514
                            value_539 = _Cell(value_538)
                            _stmt_stack[-1].append(value_539)
                            value_540 = local_t2p_l3758_ab56c9a8a7_517
                            value_541 = _Cell(value_540)
                            _stmt_stack[-1].append(value_541)
                            value_542 = local_t2p_l3759_f5007a57a2_536
                            value_543 = _Cell(value_542)
                            _stmt_stack[-1].append(value_543)
                            value_544 = _Cell(True)
                            _stmt_stack[-1].append(value_544)
                            value_545 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_539, value_541, value_543, value_544)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_546 = local_t2p_l3759_f5007a57a2_536
                        value_547 = value_546
                    value_548 = _roots.keep(value_547)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_549 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3760_4c1e7364e8_549 = value_549
                        _roots.scopes[-1].append(local_t2p_l3760_4c1e7364e8_549)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_551 = "observer"
                        value_552 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_551,))
                        local_t2p_l3761_411e1eb87f_552 = value_552
                        _roots.scopes[-1].append(local_t2p_l3761_411e1eb87f_552)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_554 = _Cell("")
                            _stmt_stack[-1].append(value_554)
                            value_555 = _Cell(0.0)
                            _stmt_stack[-1].append(value_555)
                            value_556 = _Cell("()=>{let _ro=null;const get=()=>{if(_ro)return _ro;if(!this.targetWindow||!this.targetWindow.ResizeObserver)return null;return _ro=new this.targetWindow.ResizeObserver(entries=>{entries.forEach(entry=>{const run=()=>{const node=entry.target;const index=this.indexFromElement(node);if(!node.isConnected){this.observer.unobserve(node);for(const[cacheKey,cachedNode]of this.elementsCache)if(cachedNode===node){this.elementsCache.delete(cacheKey);break}return}if(!this.isIndexInRange(index))return;if(this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,entry,this))};this.options.useAnimationFrameWithResizeObserver?requestAnimationFrame(run):run()})})};return{disconnect:()=>{var _a;(_a=get())==null||_a.disconnect();_ro=null},observe:target=>{var _a;return(_a=get())==null?void 0:_a.observe(target,{box:`border-box`})},unobserve:target=>{var _a;return(_a=get())==null?void 0:_a.unobserve(target)}}}")
                            _stmt_stack[-1].append(value_556)
                            value_557 = _Cell(False)
                            _stmt_stack[-1].append(value_557)
                            value_558 = _Cell(True)
                            _stmt_stack[-1].append(value_558)
                            value_559 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_559)
                            value_560 = _Cell(value_559)
                            _stmt_stack[-1].append(value_560)
                            value_561 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_561)
                            value_562 = _Cell(value_561)
                            _stmt_stack[-1].append(value_562)
                            def value_563(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_564 = capture0.get()
                                    value_565 = _Cell(value_564)
                                    value_566 = capture1.get()
                                    value_567 = _storage._copy_e18b50ad06c684(value_566, True)
                                    value_568 = _Cell(value_567)
                                    return value_563(value_565, value_568)
                                return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_6848____b4f6e5bbac), (state, capture0, capture1,))
                            value_569 = _roots.keep(value_563(value_560, value_562))
                            value_570 = _Cell(value_569)
                            _stmt_stack[-1].append(value_570)
                            value_571 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_554, value_555, value_556, value_557, value_558, value_570)
                            _stmt_stack[-1].append(value_571)
                            value_572 = _Cell(value_571)
                            _stmt_stack[-1].append(value_572)
                            value_573 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_573)
                            value_574 = _Cell(value_573)
                            _stmt_stack[-1].append(value_574)
                            with _roots.heap.scope_context:
                                try:
                                    value_575 = _Vector([], 0)
                                    local_t2p_l3762_ab3a624ebd_575 = _roots.bind(_Cell(value_575))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_577 = _roots.keep(local_t2p_l3762_ab3a624ebd_575)
                                value_578 = value_577
                            value_579 = _Cell(value_578)
                            _stmt_stack[-1].append(value_579)
                            value_580 = _Cell("")
                            _stmt_stack[-1].append(value_580)
                            value_581 = _Cell(False)
                            _stmt_stack[-1].append(value_581)
                            value_582 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_572, value_574, value_579, value_580, value_581)
                            _stmt_stack[-1].append(value_582)
                            local_t2p_l3763_1a13a39a73_582 = value_582
                            _roots.scopes[-1].append(local_t2p_l3763_1a13a39a73_582)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_584 = local_t2p_l3760_4c1e7364e8_549
                            value_585 = _Cell(value_584)
                            _stmt_stack[-1].append(value_585)
                            value_586 = local_t2p_l3761_411e1eb87f_552
                            value_587 = _Cell(value_586)
                            _stmt_stack[-1].append(value_587)
                            value_588 = local_t2p_l3763_1a13a39a73_582
                            value_589 = _Cell(value_588)
                            _stmt_stack[-1].append(value_589)
                            value_590 = _Cell(True)
                            _stmt_stack[-1].append(value_590)
                            value_591 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_585, value_587, value_589, value_590)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_592 = local_t2p_l3763_1a13a39a73_582
                        value_593 = value_592
                    value_594 = _roots.keep(value_593)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_595 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3764_7c9ce907e3_595 = value_595
                        _roots.scopes[-1].append(local_t2p_l3764_7c9ce907e3_595)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_597 = "range"
                        value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_597,))
                        local_t2p_l3765_b28ac7dcf4_598 = value_598
                        _roots.scopes[-1].append(local_t2p_l3765_b28ac7dcf4_598)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_600 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3766_2c9d3d8f82_600 = value_600
                            _roots.scopes[-1].append(local_t2p_l3766_2c9d3d8f82_600)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_602 = local_t2p_l3764_7c9ce907e3_595
                            value_603 = _Cell(value_602)
                            _stmt_stack[-1].append(value_603)
                            value_604 = local_t2p_l3765_b28ac7dcf4_598
                            value_605 = _Cell(value_604)
                            _stmt_stack[-1].append(value_605)
                            value_606 = local_t2p_l3766_2c9d3d8f82_600
                            value_607 = _Cell(value_606)
                            _stmt_stack[-1].append(value_607)
                            value_608 = _Cell(True)
                            _stmt_stack[-1].append(value_608)
                            value_609 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_603, value_605, value_607, value_608)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_610 = local_t2p_l3766_2c9d3d8f82_600
                        value_611 = value_610
                    value_612 = _roots.keep(value_611)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_613 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3767_b7d83a01b8_613 = value_613
                        _roots.scopes[-1].append(local_t2p_l3767_b7d83a01b8_613)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_615 = "setOptions"
                        value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_615,))
                        local_t2p_l3768_6715e27a3d_616 = value_616
                        _roots.scopes[-1].append(local_t2p_l3768_6715e27a3d_616)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_618 = _Cell("")
                            _stmt_stack[-1].append(value_618)
                            value_619 = _Cell(1.0)
                            _stmt_stack[-1].append(value_619)
                            value_620 = _Cell("opts2=>{var _a,_b;const merged={debug:false,initialOffset:0,overscan:1,paddingStart:0,paddingEnd:0,scrollPaddingStart:0,scrollPaddingEnd:0,horizontal:false,getItemKey:defaultKeyExtractor,rangeExtractor:defaultRangeExtractor,onChange:()=>{},measureElement,initialRect:{width:0,height:0},scrollMargin:0,gap:0,indexAttribute:`data-index`,initialMeasurementsCache:[],lanes:1,anchorTo:`start`,followOnAppend:false,scrollEndThreshold:1,isScrollingResetDelay:150,enabled:true,isRtl:false,useScrollendEvent:false,useAnimationFrameWithResizeObserver:false,laneAssignmentMode:`estimate`,useCachedMeasurements:false};for(const key in opts2){const v=opts2[key];if(v!==void 0)merged[key]=v}const prevOptions=this.options;let anchor=null;let followOnAppend=null;let edgeKeysChanged=false;if(prevOptions!==void 0&&prevOptions.enabled&&merged.enabled&&merged.anchorTo===`end`&&this.scrollElement!==null){const prevCount=prevOptions.count;const nextCount=merged.count;const measurements=this.getMeasurements();const prevFirstKey=prevCount>0?((_a=measurements[0])==null?void 0:_a.key)??prevOptions.getItemKey(0):null;const prevLastKey=prevCount>0?((_b=measurements[prevCount-1])==null?void 0:_b.key)??prevOptions.getItemKey(prevCount-1):null;if(nextCount!==prevCount||prevCount>0&&nextCount>0&&(merged.getItemKey(0)!==prevFirstKey||merged.getItemKey(nextCount-1)!==prevLastKey)){edgeKeysChanged=true;const item=prevCount>0?this.getVirtualItemForOffset(this.getScrollOffset())??measurements[0]:null;if(item)anchor=[item.key,this.getScrollOffset()-item.start];const behavior=merged.followOnAppend===true?`auto`:merged.followOnAppend||null;if(behavior&&nextCount>prevCount&&this.isAtEnd(prevOptions.scrollEndThreshold)&&(prevCount===0||merged.getItemKey(nextCount-1)!==prevLastKey))followOnAppend=behavior}}this.options=merged;if(edgeKeysChanged){this.pendingMin=0;this.itemSizeCacheVersion++}let anchorResolved=false;let anchorDelta=0;if(anchor&&this.scrollOffset!==null){const[anchorKey,anchorOffset]=anchor;const newMeasurements=this.getMeasurements();const{count,getItemKey}=this.options;let idx=0;while(idx<count&&getItemKey(idx)!==anchorKey)idx++;if(idx<count){const anchorItem=newMeasurements[idx];if(anchorItem){const newOffset=Math.max(0,anchorItem.start+anchorOffset);if(newOffset!==this.scrollOffset){anchorDelta=newOffset-this.scrollOffset;this.scrollOffset=newOffset;anchorResolved=true}}}}if(anchorResolved||followOnAppend)this.pendingScrollAnchor=[anchorResolved?anchor[0]:null,anchorResolved?anchor[1]:0,followOnAppend,anchorDelta]}")
                            _stmt_stack[-1].append(value_620)
                            value_621 = _Cell(False)
                            _stmt_stack[-1].append(value_621)
                            value_622 = _Cell(True)
                            _stmt_stack[-1].append(value_622)
                            value_623 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_623)
                            value_624 = _Cell(value_623)
                            _stmt_stack[-1].append(value_624)
                            value_625 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_625)
                            value_626 = _Cell(value_625)
                            _stmt_stack[-1].append(value_626)
                            value_627 = local_t2p_l3668_17c4249efd_6.get()
                            _stmt_stack[-1].append(value_627)
                            value_628 = _Cell(value_627)
                            _stmt_stack[-1].append(value_628)
                            value_629 = local_t2p_l3669_28d9a25999_7.get()
                            _stmt_stack[-1].append(value_629)
                            value_630 = _Cell(value_629)
                            _stmt_stack[-1].append(value_630)
                            value_631 = local_t2p_l3671_de64281709_9.get()
                            _stmt_stack[-1].append(value_631)
                            value_632 = _Cell(value_631)
                            _stmt_stack[-1].append(value_632)
                            def value_633(capture0, capture1, capture2, capture3, capture4):
                                def invoke(argument5, argument6, argument7, argument8):
                                    return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                def clone():
                                    value_634 = capture0.get()
                                    value_635 = _Cell(value_634)
                                    value_636 = capture1.get()
                                    value_637 = _storage._copy_e18b50ad06c684(value_636, True)
                                    value_638 = _Cell(value_637)
                                    value_639 = capture2.get()
                                    value_640 = _Cell(value_639)
                                    value_641 = capture3.get()
                                    value_642 = _Cell(value_641)
                                    value_643 = capture4.get()
                                    value_644 = _Cell(value_643)
                                    return value_633(value_635, value_638, value_640, value_642, value_644)
                                return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_7821____8df9c19a7e), (state, capture0, capture1, capture2, capture3, capture4,))
                            value_645 = _roots.keep(value_633(value_624, value_626, value_628, value_630, value_632))
                            value_646 = _Cell(value_645)
                            _stmt_stack[-1].append(value_646)
                            value_647 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_618, value_619, value_620, value_621, value_622, value_646)
                            _stmt_stack[-1].append(value_647)
                            local_t2p_l3769_6b22329368_647 = value_647
                            _roots.scopes[-1].append(local_t2p_l3769_6b22329368_647)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_649 = local_t2p_l3767_b7d83a01b8_613
                            value_650 = _Cell(value_649)
                            _stmt_stack[-1].append(value_650)
                            value_651 = local_t2p_l3768_6715e27a3d_616
                            value_652 = _Cell(value_651)
                            _stmt_stack[-1].append(value_652)
                            value_653 = local_t2p_l3769_6b22329368_647
                            value_654 = _Cell(value_653)
                            _stmt_stack[-1].append(value_654)
                            value_655 = _Cell(True)
                            _stmt_stack[-1].append(value_655)
                            value_656 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_650, value_652, value_654, value_655)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_657 = local_t2p_l3769_6b22329368_647
                        value_658 = value_657
                    value_659 = _roots.keep(value_658)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_660 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3770_548f13b218_660 = value_660
                        _roots.scopes[-1].append(local_t2p_l3770_548f13b218_660)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_662 = "notify"
                        value_663 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_662,))
                        local_t2p_l3771_11c297e8ba_663 = value_663
                        _roots.scopes[-1].append(local_t2p_l3771_11c297e8ba_663)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_665 = _Cell("")
                            _stmt_stack[-1].append(value_665)
                            value_666 = _Cell(1.0)
                            _stmt_stack[-1].append(value_666)
                            value_667 = _Cell("sync=>{var _a,_b;(_b=(_a=this.options).onChange)==null||_b.call(_a,this,sync)}")
                            _stmt_stack[-1].append(value_667)
                            value_668 = _Cell(False)
                            _stmt_stack[-1].append(value_668)
                            value_669 = _Cell(True)
                            _stmt_stack[-1].append(value_669)
                            value_670 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_670)
                            value_671 = _Cell(value_670)
                            _stmt_stack[-1].append(value_671)
                            value_672 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_672)
                            value_673 = _Cell(value_672)
                            _stmt_stack[-1].append(value_673)
                            def value_674(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_675 = capture0.get()
                                    value_676 = _Cell(value_675)
                                    value_677 = capture1.get()
                                    value_678 = _storage._copy_e18b50ad06c684(value_677, True)
                                    value_679 = _Cell(value_678)
                                    return value_674(value_676, value_679)
                                return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_10361___99357b9c00), (state, capture0, capture1,))
                            value_680 = _roots.keep(value_674(value_671, value_673))
                            value_681 = _Cell(value_680)
                            _stmt_stack[-1].append(value_681)
                            value_682 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_665, value_666, value_667, value_668, value_669, value_681)
                            _stmt_stack[-1].append(value_682)
                            local_t2p_l3772_b90f084d91_682 = value_682
                            _roots.scopes[-1].append(local_t2p_l3772_b90f084d91_682)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_684 = local_t2p_l3770_548f13b218_660
                            value_685 = _Cell(value_684)
                            _stmt_stack[-1].append(value_685)
                            value_686 = local_t2p_l3771_11c297e8ba_663
                            value_687 = _Cell(value_686)
                            _stmt_stack[-1].append(value_687)
                            value_688 = local_t2p_l3772_b90f084d91_682
                            value_689 = _Cell(value_688)
                            _stmt_stack[-1].append(value_689)
                            value_690 = _Cell(True)
                            _stmt_stack[-1].append(value_690)
                            value_691 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_685, value_687, value_689, value_690)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_692 = local_t2p_l3772_b90f084d91_682
                        value_693 = value_692
                    value_694 = _roots.keep(value_693)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_695 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3773_fc636313f6_695 = value_695
                        _roots.scopes[-1].append(local_t2p_l3773_fc636313f6_695)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_697 = "maybeNotify"
                        value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_697,))
                        local_t2p_l3774_ac82cef098_698 = value_698
                        _roots.scopes[-1].append(local_t2p_l3774_ac82cef098_698)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_700 = local_t2p_l3664_a724dc8c4a_2.get()
                            _stmt_stack[-1].append(value_700)
                            value_701 = _Cell(value_700)
                            _stmt_stack[-1].append(value_701)
                            value_702 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_701)
                            _stmt_stack[-1].append(value_702)
                            value_703 = _Cell(value_702)
                            _stmt_stack[-1].append(value_703)
                            value_704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_704)
                            value_705 = _Cell(value_704)
                            _stmt_stack[-1].append(value_705)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_706 = _Cell("")
                                    _stmt_stack[-1].append(value_706)
                                    value_707 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_707)
                                    value_708 = _Cell("()=>{this.calculateRange();return[this.isScrolling,this.range?this.range.startIndex:null,this.range?this.range.endIndex:null]}")
                                    _stmt_stack[-1].append(value_708)
                                    value_709 = _Cell(False)
                                    _stmt_stack[-1].append(value_709)
                                    value_710 = _Cell(True)
                                    _stmt_stack[-1].append(value_710)
                                    value_711 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_711)
                                    value_712 = _Cell(value_711)
                                    _stmt_stack[-1].append(value_712)
                                    value_713 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_713)
                                    value_714 = _Cell(value_713)
                                    _stmt_stack[-1].append(value_714)
                                    def value_715(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_716 = capture0.get()
                                            value_717 = _Cell(value_716)
                                            value_718 = capture1.get()
                                            value_719 = _storage._copy_e18b50ad06c684(value_718, True)
                                            value_720 = _Cell(value_719)
                                            return value_715(value_717, value_720)
                                        return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_10462___b45a1d7437), (state, capture0, capture1,))
                                    value_721 = _roots.keep(value_715(value_712, value_714))
                                    value_722 = _Cell(value_721)
                                    _stmt_stack[-1].append(value_722)
                                    value_723 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_706, value_707, value_708, value_709, value_710, value_722)
                                    _stmt_stack[-1].append(value_723)
                                    value_724 = _Cell(value_723)
                                    _stmt_stack[-1].append(value_724)
                                    value_725 = _Cell("")
                                    _stmt_stack[-1].append(value_725)
                                    value_726 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_726)
                                    value_727 = _Cell("isScrolling=>{this.notify(isScrolling)}")
                                    _stmt_stack[-1].append(value_727)
                                    value_728 = _Cell(False)
                                    _stmt_stack[-1].append(value_728)
                                    value_729 = _Cell(True)
                                    _stmt_stack[-1].append(value_729)
                                    value_730 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_730)
                                    value_731 = _Cell(value_730)
                                    _stmt_stack[-1].append(value_731)
                                    value_732 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_732)
                                    value_733 = _Cell(value_732)
                                    _stmt_stack[-1].append(value_733)
                                    def value_734(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_735 = capture0.get()
                                            value_736 = _Cell(value_735)
                                            value_737 = capture1.get()
                                            value_738 = _storage._copy_e18b50ad06c684(value_737, True)
                                            value_739 = _Cell(value_738)
                                            return value_734(value_736, value_739)
                                        return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_10589___0d3f4a9304), (state, capture0, capture1,))
                                    value_740 = _roots.keep(value_734(value_731, value_733))
                                    value_741 = _Cell(value_740)
                                    _stmt_stack[-1].append(value_741)
                                    value_742 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_725, value_726, value_727, value_728, value_729, value_741)
                                    _stmt_stack[-1].append(value_742)
                                    value_743 = _Cell(value_742)
                                    _stmt_stack[-1].append(value_743)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_744 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_744)
                                            local_t2p_l3775_909d47695d_744 = value_744
                                            _roots.scopes[-1].append(local_t2p_l3775_909d47695d_744)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_746 = local_t2p_l3775_909d47695d_744
                                            value_747 = _Cell(value_746)
                                            _stmt_stack[-1].append(value_747)
                                            value_748 = _Cell("key")
                                            _stmt_stack[-1].append(value_748)
                                            value_749 = False
                                            value_750 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_749,))
                                            _stmt_stack[-1].append(value_750)
                                            value_751 = _Cell(value_750)
                                            _stmt_stack[-1].append(value_751)
                                            value_752 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_747, value_748, value_751)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_753 = local_t2p_l3775_909d47695d_744
                                            value_754 = _Cell(value_753)
                                            _stmt_stack[-1].append(value_754)
                                            value_755 = _Cell("debug")
                                            _stmt_stack[-1].append(value_755)
                                            value_756 = _Cell("debug")
                                            _stmt_stack[-1].append(value_756)
                                            value_757 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_757)
                                            value_758 = _Cell("()=>this.options.debug")
                                            _stmt_stack[-1].append(value_758)
                                            value_759 = _Cell(False)
                                            _stmt_stack[-1].append(value_759)
                                            value_760 = _Cell(True)
                                            _stmt_stack[-1].append(value_760)
                                            value_761 = local_t2p_l3662_61f7a59b07_0.get()
                                            _stmt_stack[-1].append(value_761)
                                            value_762 = _Cell(value_761)
                                            _stmt_stack[-1].append(value_762)
                                            value_763 = local_t2p_l3674_1a2dc82137_12.get()
                                            _stmt_stack[-1].append(value_763)
                                            value_764 = _Cell(value_763)
                                            _stmt_stack[-1].append(value_764)
                                            def value_765(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_766 = capture0.get()
                                                    value_767 = _Cell(value_766)
                                                    value_768 = capture1.get()
                                                    value_769 = _storage._copy_e18b50ad06c684(value_768, True)
                                                    value_770 = _Cell(value_769)
                                                    return value_765(value_767, value_770)
                                                return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_10646___223e9f8e32), (state, capture0, capture1,))
                                            value_771 = _roots.keep(value_765(value_762, value_764))
                                            value_772 = _Cell(value_771)
                                            _stmt_stack[-1].append(value_772)
                                            value_773 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_756, value_757, value_758, value_759, value_760, value_772)
                                            _stmt_stack[-1].append(value_773)
                                            value_774 = _Cell(value_773)
                                            _stmt_stack[-1].append(value_774)
                                            value_775 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_754, value_755, value_774)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_776 = local_t2p_l3775_909d47695d_744
                                            value_777 = _Cell(value_776)
                                            _stmt_stack[-1].append(value_777)
                                            value_778 = _Cell("initialDeps")
                                            _stmt_stack[-1].append(value_778)
                                            def value_779():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_780 = local_t2p_l3674_1a2dc82137_12.get()
                                                        _stmt_stack[-1].append(value_780)
                                                        value_781 = _Cell(value_780)
                                                        _stmt_stack[-1].append(value_781)
                                                        value_782 = _Cell("isScrolling")
                                                        _stmt_stack[-1].append(value_782)
                                                        value_783 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_781, value_782)
                                                        _stmt_stack[-1].append(value_783)
                                                        value_784 = _Cell(value_783)
                                                        _stmt_stack[-1].append(value_784)
                                                        value_785 = local_t2p_l3674_1a2dc82137_12.get()
                                                        _stmt_stack[-1].append(value_785)
                                                        value_786 = _Cell(value_785)
                                                        _stmt_stack[-1].append(value_786)
                                                        value_787 = _Cell("range")
                                                        _stmt_stack[-1].append(value_787)
                                                        value_788 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_786, value_787)
                                                        _stmt_stack[-1].append(value_788)
                                                        value_789 = _Cell(value_788)
                                                        _stmt_stack[-1].append(value_789)
                                                        value_790 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_789)
                                                        if value_790:
                                                            value_792 = local_t2p_l3674_1a2dc82137_12.get()
                                                            _stmt_stack[-1].append(value_792)
                                                            value_793 = _Cell(value_792)
                                                            _stmt_stack[-1].append(value_793)
                                                            value_794 = _Cell("range")
                                                            _stmt_stack[-1].append(value_794)
                                                            value_795 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_793, value_794)
                                                            _stmt_stack[-1].append(value_795)
                                                            value_796 = _Cell(value_795)
                                                            _stmt_stack[-1].append(value_796)
                                                            value_797 = _Cell("startIndex")
                                                            _stmt_stack[-1].append(value_797)
                                                            value_798 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_796, value_797)
                                                            _stmt_stack[-1].append(value_798)
                                                            value_791 = value_798
                                                        else:
                                                            value_799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                            _stmt_stack[-1].append(value_799)
                                                            value_791 = value_799
                                                        value_800 = _Cell(value_791)
                                                        _stmt_stack[-1].append(value_800)
                                                        value_801 = local_t2p_l3674_1a2dc82137_12.get()
                                                        _stmt_stack[-1].append(value_801)
                                                        value_802 = _Cell(value_801)
                                                        _stmt_stack[-1].append(value_802)
                                                        value_803 = _Cell("range")
                                                        _stmt_stack[-1].append(value_803)
                                                        value_804 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_802, value_803)
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = _Cell(value_804)
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_805)
                                                        if value_806:
                                                            value_808 = local_t2p_l3674_1a2dc82137_12.get()
                                                            _stmt_stack[-1].append(value_808)
                                                            value_809 = _Cell(value_808)
                                                            _stmt_stack[-1].append(value_809)
                                                            value_810 = _Cell("range")
                                                            _stmt_stack[-1].append(value_810)
                                                            value_811 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_809, value_810)
                                                            _stmt_stack[-1].append(value_811)
                                                            value_812 = _Cell(value_811)
                                                            _stmt_stack[-1].append(value_812)
                                                            value_813 = _Cell("endIndex")
                                                            _stmt_stack[-1].append(value_813)
                                                            value_814 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_812, value_813)
                                                            _stmt_stack[-1].append(value_814)
                                                            value_807 = value_814
                                                        else:
                                                            value_815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                            _stmt_stack[-1].append(value_815)
                                                            value_807 = value_815
                                                        value_816 = _Cell(value_807)
                                                        _stmt_stack[-1].append(value_816)
                                                        value_817 = _roots.keep(_Vector([value_784, value_800, value_816], 3))
                                                        local_t2p_l3776_49ac1997a0_817 = _roots.bind(_Cell(value_817))
                                                    value_819 = _roots.keep(local_t2p_l3776_49ac1997a0_817)
                                                    value_820 = value_819
                                                return value_820
                                            value_821 = _roots.keep(value_779())
                                            value_822 = _Cell(value_821)
                                            _stmt_stack[-1].append(value_822)
                                            value_823 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_822)
                                            _stmt_stack[-1].append(value_823)
                                            value_824 = _Cell(value_823)
                                            _stmt_stack[-1].append(value_824)
                                            value_825 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_777, value_778, value_824)
                                        value_826 = local_t2p_l3775_909d47695d_744
                                        value_827 = value_826
                                    value_828 = _Cell(value_827)
                                    _stmt_stack[-1].append(value_828)
                                    value_829 = _roots.keep(_Vector([value_724, value_743, value_828], 3))
                                    local_t2p_l3777_250be2a6d6_829 = _roots.bind(_Cell(value_829))
                                value_831 = _roots.keep(local_t2p_l3777_250be2a6d6_829)
                                value_832 = value_831
                            value_833 = _Cell(value_832)
                            _stmt_stack[-1].append(value_833)
                            value_834 = _Cell("memo")
                            _stmt_stack[-1].append(value_834)
                            value_835 = _Cell(True)
                            _stmt_stack[-1].append(value_835)
                            value_836 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_703, value_705, value_833, value_834, value_835)
                            _stmt_stack[-1].append(value_836)
                            local_t2p_l3778_e8c49bfea9_836 = value_836
                            _roots.scopes[-1].append(local_t2p_l3778_e8c49bfea9_836)
                        _stmt_stack.append([])
                        try:
                            value_838 = local_t2p_l3773_fc636313f6_695
                            value_839 = _Cell(value_838)
                            _stmt_stack[-1].append(value_839)
                            value_840 = local_t2p_l3774_ac82cef098_698
                            value_841 = _Cell(value_840)
                            _stmt_stack[-1].append(value_841)
                            value_842 = local_t2p_l3778_e8c49bfea9_836
                            value_843 = _Cell(value_842)
                            _stmt_stack[-1].append(value_843)
                            value_844 = _Cell(True)
                            _stmt_stack[-1].append(value_844)
                            value_845 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_839, value_841, value_843, value_844)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_846 = local_t2p_l3778_e8c49bfea9_836
                        value_847 = value_846
                    value_848 = _roots.keep(value_847)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_849 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3779_0a050c21c5_849 = value_849
                        _roots.scopes[-1].append(local_t2p_l3779_0a050c21c5_849)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_851 = "cleanup"
                        value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_851,))
                        local_t2p_l3780_3fe2713f17_852 = value_852
                        _roots.scopes[-1].append(local_t2p_l3780_3fe2713f17_852)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_854 = _Cell("")
                            _stmt_stack[-1].append(value_854)
                            value_855 = _Cell(0.0)
                            _stmt_stack[-1].append(value_855)
                            value_856 = _Cell("()=>{this.unsubs.filter(Boolean).forEach(d=>d());this.unsubs=[];this.observer.disconnect();if(this.rafId!=null&&this.targetWindow){this.targetWindow.cancelAnimationFrame(this.rafId);this.rafId=null}this.scrollState=null;this.isScrolling=false;this.scrollDirection=null;this._iosDeferredAdjustment=0;this._iosTouching=false;this._iosJustTouchEnded=false;this.scrollElement=null;this.targetWindow=null}")
                            _stmt_stack[-1].append(value_856)
                            value_857 = _Cell(False)
                            _stmt_stack[-1].append(value_857)
                            value_858 = _Cell(True)
                            _stmt_stack[-1].append(value_858)
                            value_859 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_859)
                            value_860 = _Cell(value_859)
                            _stmt_stack[-1].append(value_860)
                            value_861 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_861)
                            value_862 = _Cell(value_861)
                            _stmt_stack[-1].append(value_862)
                            def value_863(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_864 = capture0.get()
                                    value_865 = _Cell(value_864)
                                    value_866 = capture1.get()
                                    value_867 = _storage._copy_e18b50ad06c684(value_866, True)
                                    value_868 = _Cell(value_867)
                                    return value_863(value_865, value_868)
                                return _Function(fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_10789___1bb039bc24), (state, capture0, capture1,))
                            value_869 = _roots.keep(value_863(value_860, value_862))
                            value_870 = _Cell(value_869)
                            _stmt_stack[-1].append(value_870)
                            value_871 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_854, value_855, value_856, value_857, value_858, value_870)
                            _stmt_stack[-1].append(value_871)
                            local_t2p_l3781_56a85caff1_871 = value_871
                            _roots.scopes[-1].append(local_t2p_l3781_56a85caff1_871)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_873 = local_t2p_l3779_0a050c21c5_849
                            value_874 = _Cell(value_873)
                            _stmt_stack[-1].append(value_874)
                            value_875 = local_t2p_l3780_3fe2713f17_852
                            value_876 = _Cell(value_875)
                            _stmt_stack[-1].append(value_876)
                            value_877 = local_t2p_l3781_56a85caff1_871
                            value_878 = _Cell(value_877)
                            _stmt_stack[-1].append(value_878)
                            value_879 = _Cell(True)
                            _stmt_stack[-1].append(value_879)
                            value_880 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_874, value_876, value_878, value_879)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_881 = local_t2p_l3781_56a85caff1_871
                        value_882 = value_881
                    value_883 = _roots.keep(value_882)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_884 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3782_bfb2a0bdec_884 = value_884
                        _roots.scopes[-1].append(local_t2p_l3782_bfb2a0bdec_884)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_886 = "_didMount"
                        value_887 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_886,))
                        local_t2p_l3783_426498d3d6_887 = value_887
                        _roots.scopes[-1].append(local_t2p_l3783_426498d3d6_887)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_889 = _Cell("")
                            _stmt_stack[-1].append(value_889)
                            value_890 = _Cell(0.0)
                            _stmt_stack[-1].append(value_890)
                            value_891 = _Cell("()=>{return()=>{this.cleanup()}}")
                            _stmt_stack[-1].append(value_891)
                            value_892 = _Cell(False)
                            _stmt_stack[-1].append(value_892)
                            value_893 = _Cell(True)
                            _stmt_stack[-1].append(value_893)
                            value_894 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_894)
                            value_895 = _Cell(value_894)
                            _stmt_stack[-1].append(value_895)
                            value_896 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_896)
                            value_897 = _Cell(value_896)
                            _stmt_stack[-1].append(value_897)
                            def value_898(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_899 = capture0.get()
                                    value_900 = _Cell(value_899)
                                    value_901 = capture1.get()
                                    value_902 = _storage._copy_e18b50ad06c684(value_901, True)
                                    value_903 = _Cell(value_902)
                                    return value_898(value_900, value_903)
                                return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_11205___09aa725c2a), (state, capture0, capture1,))
                            value_904 = _roots.keep(value_898(value_895, value_897))
                            value_905 = _Cell(value_904)
                            _stmt_stack[-1].append(value_905)
                            value_906 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_889, value_890, value_891, value_892, value_893, value_905)
                            _stmt_stack[-1].append(value_906)
                            local_t2p_l3784_56de542c2e_906 = value_906
                            _roots.scopes[-1].append(local_t2p_l3784_56de542c2e_906)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_908 = local_t2p_l3782_bfb2a0bdec_884
                            value_909 = _Cell(value_908)
                            _stmt_stack[-1].append(value_909)
                            value_910 = local_t2p_l3783_426498d3d6_887
                            value_911 = _Cell(value_910)
                            _stmt_stack[-1].append(value_911)
                            value_912 = local_t2p_l3784_56de542c2e_906
                            value_913 = _Cell(value_912)
                            _stmt_stack[-1].append(value_913)
                            value_914 = _Cell(True)
                            _stmt_stack[-1].append(value_914)
                            value_915 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_909, value_911, value_913, value_914)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_916 = local_t2p_l3784_56de542c2e_906
                        value_917 = value_916
                    value_918 = _roots.keep(value_917)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_919 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3785_abce7e9b55_919 = value_919
                        _roots.scopes[-1].append(local_t2p_l3785_abce7e9b55_919)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_921 = "_willUpdate"
                        value_922 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_921,))
                        local_t2p_l3786_8e961de0fb_922 = value_922
                        _roots.scopes[-1].append(local_t2p_l3786_8e961de0fb_922)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_924 = _Cell("")
                            _stmt_stack[-1].append(value_924)
                            value_925 = _Cell(0.0)
                            _stmt_stack[-1].append(value_925)
                            value_926 = _Cell("()=>{var _a;const scrollElement=this.options.enabled?this.options.getScrollElement():null;if(this.scrollElement!==scrollElement){this.cleanup();if(!scrollElement){this.maybeNotify();return}this.scrollElement=scrollElement;if(this.scrollElement&&`ownerDocument`in this.scrollElement)this.targetWindow=this.scrollElement.ownerDocument.defaultView;else this.targetWindow=((_a=this.scrollElement)==null?void 0:_a.window)??null;this.elementsCache.forEach(cached=>{this.observer.observe(cached)});this.unsubs.push(this.options.observeElementRect(this,rect=>{this.scrollRect=rect;this.maybeNotify()}));this.unsubs.push(this.options.observeElementOffset(this,(offset,isScrolling)=>{if(isScrolling&&this._intendedScrollOffset===null&&offset===this.scrollOffset)return;if(this._intendedScrollOffset!==null&&Math.abs(offset-this._intendedScrollOffset)<1.5)offset=this._intendedScrollOffset;this._intendedScrollOffset=null;this.scrollAdjustments=0;const prevOffset=this.getScrollOffset();this.scrollDirection=isScrolling?prevOffset===offset?this.scrollDirection:prevOffset<offset?`forward`:`backward`:null;this.scrollOffset=offset;this.isScrolling=isScrolling;this._flushIosDeferredIfReady();if(this.scrollState)this.scheduleScrollReconcile();this.maybeNotify()}));if(`addEventListener`in this.scrollElement){const scrollEl=this.scrollElement;const onTouchStart=()=>{this._iosTouching=true;this._iosJustTouchEnded=false;if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}};const onTouchEnd=()=>{this._iosTouching=false;if(!isIOSWebKit()||this.targetWindow==null)return;this._iosJustTouchEnded=true;this._iosTouchEndTimerId=this.targetWindow.setTimeout(()=>{this._iosJustTouchEnded=false;this._iosTouchEndTimerId=null;this._flushIosDeferredIfReady()},150)};scrollEl.addEventListener(`touchstart`,onTouchStart,addEventListenerOptions);scrollEl.addEventListener(`touchend`,onTouchEnd,addEventListenerOptions);this.unsubs.push(()=>{scrollEl.removeEventListener(`touchstart`,onTouchStart);scrollEl.removeEventListener(`touchend`,onTouchEnd);if(this._iosTouchEndTimerId!==null&&this.targetWindow!=null){this.targetWindow.clearTimeout(this._iosTouchEndTimerId);this._iosTouchEndTimerId=null}})}this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0})}const anchor=this.pendingScrollAnchor;this.pendingScrollAnchor=null;if(anchor&&this.scrollElement&&this.options.enabled){const[key,_offset,followOnAppend,anchorDelta]=anchor;if(key!==null&&!followOnAppend)if(isIOSWebKit()&&(this.isScrolling||this._iosTouching||this._iosJustTouchEnded)){if(anchorDelta!==0)this._iosDeferredAdjustment+=anchorDelta}else this._scrollToOffset(this.getScrollOffset(),{adjustments:void 0,behavior:void 0});if(followOnAppend)this.scrollToEnd({behavior:followOnAppend})}}")
                            _stmt_stack[-1].append(value_926)
                            value_927 = _Cell(False)
                            _stmt_stack[-1].append(value_927)
                            value_928 = _Cell(True)
                            _stmt_stack[-1].append(value_928)
                            value_929 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_929)
                            value_930 = _Cell(value_929)
                            _stmt_stack[-1].append(value_930)
                            value_931 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_931)
                            value_932 = _Cell(value_931)
                            _stmt_stack[-1].append(value_932)
                            value_933 = local_t2p_l3667_cfeaf7a61b_5.get()
                            _stmt_stack[-1].append(value_933)
                            value_934 = _Cell(value_933)
                            _stmt_stack[-1].append(value_934)
                            value_935 = local_t2p_l3670_662bef432c_8.get()
                            _stmt_stack[-1].append(value_935)
                            value_936 = _Cell(value_935)
                            _stmt_stack[-1].append(value_936)
                            def value_937(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_938 = capture0.get()
                                    value_939 = _Cell(value_938)
                                    value_940 = capture1.get()
                                    value_941 = _storage._copy_e18b50ad06c684(value_940, True)
                                    value_942 = _Cell(value_941)
                                    value_943 = capture2.get()
                                    value_944 = _Cell(value_943)
                                    value_945 = capture3.get()
                                    value_946 = _Cell(value_945)
                                    return value_937(value_939, value_942, value_944, value_946)
                                return _Function(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1, invoke, clone, state._function_code(unit_8ce6fe68a7a5.fn_chunk_react_virtual_mjs_t2p_call_11255___aae26942d1), (state, capture0, capture1, capture2, capture3,))
                            value_947 = _roots.keep(value_937(value_930, value_932, value_934, value_936))
                            value_948 = _Cell(value_947)
                            _stmt_stack[-1].append(value_948)
                            value_949 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_924, value_925, value_926, value_927, value_928, value_948)
                            _stmt_stack[-1].append(value_949)
                            local_t2p_l3787_c7d69650d6_949 = value_949
                            _roots.scopes[-1].append(local_t2p_l3787_c7d69650d6_949)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_951 = local_t2p_l3785_abce7e9b55_919
                            value_952 = _Cell(value_951)
                            _stmt_stack[-1].append(value_952)
                            value_953 = local_t2p_l3786_8e961de0fb_922
                            value_954 = _Cell(value_953)
                            _stmt_stack[-1].append(value_954)
                            value_955 = local_t2p_l3787_c7d69650d6_949
                            value_956 = _Cell(value_955)
                            _stmt_stack[-1].append(value_956)
                            value_957 = _Cell(True)
                            _stmt_stack[-1].append(value_957)
                            value_958 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_952, value_954, value_956, value_957)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_959 = local_t2p_l3787_c7d69650d6_949
                        value_960 = value_959
                    value_961 = _roots.keep(value_960)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_962 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3788_5e914b8f23_962 = value_962
                        _roots.scopes[-1].append(local_t2p_l3788_5e914b8f23_962)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_964 = "_flushIosDeferredIfReady"
                        value_965 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_964,))
                        local_t2p_l3789_f969c2b7ad_965 = value_965
                        _roots.scopes[-1].append(local_t2p_l3789_f969c2b7ad_965)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_967 = _Cell("")
                            _stmt_stack[-1].append(value_967)
                            value_968 = _Cell(0.0)
                            _stmt_stack[-1].append(value_968)
                            value_969 = _Cell("()=>{if(this._iosDeferredAdjustment===0)return;if(this.isScrolling)return;if(this._iosTouching)return;if(this._iosJustTouchEnded)return;const cur=this.getScrollOffset();const max=this.getMaxScrollOffset();if(cur<0||cur>max)return;if(this._iosDeferredAdjustment<0&&cur>=max-1){this._iosDeferredAdjustment=0;return}const delta=this._iosDeferredAdjustment;this._iosDeferredAdjustment=0;this._scrollToOffset(cur,{adjustments:this.scrollAdjustments+=delta,behavior:void 0})}")
                            _stmt_stack[-1].append(value_969)
                            value_970 = _Cell(False)
                            _stmt_stack[-1].append(value_970)
                            value_971 = _Cell(True)
                            _stmt_stack[-1].append(value_971)
                            value_972 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_972)
                            value_973 = _Cell(value_972)
                            _stmt_stack[-1].append(value_973)
                            value_974 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_974)
                            value_975 = _Cell(value_974)
                            _stmt_stack[-1].append(value_975)
                            def value_976(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_977 = capture0.get()
                                    value_978 = _Cell(value_977)
                                    value_979 = capture1.get()
                                    value_980 = _storage._copy_e18b50ad06c684(value_979, True)
                                    value_981 = _Cell(value_980)
                                    return value_976(value_978, value_981)
                                return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14137___da63d5df29), (state, capture0, capture1,))
                            value_982 = _roots.keep(value_976(value_973, value_975))
                            value_983 = _Cell(value_982)
                            _stmt_stack[-1].append(value_983)
                            value_984 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_967, value_968, value_969, value_970, value_971, value_983)
                            _stmt_stack[-1].append(value_984)
                            local_t2p_l3790_1a03352664_984 = value_984
                            _roots.scopes[-1].append(local_t2p_l3790_1a03352664_984)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_986 = local_t2p_l3788_5e914b8f23_962
                            value_987 = _Cell(value_986)
                            _stmt_stack[-1].append(value_987)
                            value_988 = local_t2p_l3789_f969c2b7ad_965
                            value_989 = _Cell(value_988)
                            _stmt_stack[-1].append(value_989)
                            value_990 = local_t2p_l3790_1a03352664_984
                            value_991 = _Cell(value_990)
                            _stmt_stack[-1].append(value_991)
                            value_992 = _Cell(True)
                            _stmt_stack[-1].append(value_992)
                            value_993 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_987, value_989, value_991, value_992)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_994 = local_t2p_l3790_1a03352664_984
                        value_995 = value_994
                    value_996 = _roots.keep(value_995)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_997 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3791_6fcf2a2e7b_997 = value_997
                        _roots.scopes[-1].append(local_t2p_l3791_6fcf2a2e7b_997)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_999 = "rafId"
                        value_1000 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_999,))
                        local_t2p_l3792_c3f9b5b158_1000 = value_1000
                        _roots.scopes[-1].append(local_t2p_l3792_c3f9b5b158_1000)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_1002 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                            local_t2p_l3793_cb784304fb_1002 = value_1002
                            _roots.scopes[-1].append(local_t2p_l3793_cb784304fb_1002)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1004 = local_t2p_l3791_6fcf2a2e7b_997
                            value_1005 = _Cell(value_1004)
                            _stmt_stack[-1].append(value_1005)
                            value_1006 = local_t2p_l3792_c3f9b5b158_1000
                            value_1007 = _Cell(value_1006)
                            _stmt_stack[-1].append(value_1007)
                            value_1008 = local_t2p_l3793_cb784304fb_1002
                            value_1009 = _Cell(value_1008)
                            _stmt_stack[-1].append(value_1009)
                            value_1010 = _Cell(True)
                            _stmt_stack[-1].append(value_1010)
                            value_1011 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1005, value_1007, value_1009, value_1010)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1012 = local_t2p_l3793_cb784304fb_1002
                        value_1013 = value_1012
                    value_1014 = _roots.keep(value_1013)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1015 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3794_19e1c60935_1015 = value_1015
                        _roots.scopes[-1].append(local_t2p_l3794_19e1c60935_1015)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1017 = "getSize"
                        value_1018 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1017,))
                        local_t2p_l3795_7f03476849_1018 = value_1018
                        _roots.scopes[-1].append(local_t2p_l3795_7f03476849_1018)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1020 = _Cell("")
                            _stmt_stack[-1].append(value_1020)
                            value_1021 = _Cell(0.0)
                            _stmt_stack[-1].append(value_1021)
                            value_1022 = _Cell("()=>{if(!this.options.enabled){this.scrollRect=null;return 0}this.scrollRect=this.scrollRect??this.options.initialRect;return this.scrollRect[this.options.horizontal?`width`:`height`]}")
                            _stmt_stack[-1].append(value_1022)
                            value_1023 = _Cell(False)
                            _stmt_stack[-1].append(value_1023)
                            value_1024 = _Cell(True)
                            _stmt_stack[-1].append(value_1024)
                            value_1025 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1025)
                            value_1026 = _Cell(value_1025)
                            _stmt_stack[-1].append(value_1026)
                            value_1027 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1027)
                            value_1028 = _Cell(value_1027)
                            _stmt_stack[-1].append(value_1028)
                            def value_1029(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1030 = capture0.get()
                                    value_1031 = _Cell(value_1030)
                                    value_1032 = capture1.get()
                                    value_1033 = _storage._copy_e18b50ad06c684(value_1032, True)
                                    value_1034 = _Cell(value_1033)
                                    return value_1029(value_1031, value_1034)
                                return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_14636___604374d704), (state, capture0, capture1,))
                            value_1035 = _roots.keep(value_1029(value_1026, value_1028))
                            value_1036 = _Cell(value_1035)
                            _stmt_stack[-1].append(value_1036)
                            value_1037 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1020, value_1021, value_1022, value_1023, value_1024, value_1036)
                            _stmt_stack[-1].append(value_1037)
                            local_t2p_l3796_51a91ac0ee_1037 = value_1037
                            _roots.scopes[-1].append(local_t2p_l3796_51a91ac0ee_1037)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1039 = local_t2p_l3794_19e1c60935_1015
                            value_1040 = _Cell(value_1039)
                            _stmt_stack[-1].append(value_1040)
                            value_1041 = local_t2p_l3795_7f03476849_1018
                            value_1042 = _Cell(value_1041)
                            _stmt_stack[-1].append(value_1042)
                            value_1043 = local_t2p_l3796_51a91ac0ee_1037
                            value_1044 = _Cell(value_1043)
                            _stmt_stack[-1].append(value_1044)
                            value_1045 = _Cell(True)
                            _stmt_stack[-1].append(value_1045)
                            value_1046 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1040, value_1042, value_1044, value_1045)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1047 = local_t2p_l3796_51a91ac0ee_1037
                        value_1048 = value_1047
                    value_1049 = _roots.keep(value_1048)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1050 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3797_23bbb3c59a_1050 = value_1050
                        _roots.scopes[-1].append(local_t2p_l3797_23bbb3c59a_1050)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1052 = "getScrollOffset"
                        value_1053 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1052,))
                        local_t2p_l3798_be457ca50d_1053 = value_1053
                        _roots.scopes[-1].append(local_t2p_l3798_be457ca50d_1053)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1055 = _Cell("")
                            _stmt_stack[-1].append(value_1055)
                            value_1056 = _Cell(0.0)
                            _stmt_stack[-1].append(value_1056)
                            value_1057 = _Cell("()=>{if(!this.options.enabled){this.scrollOffset=null;return 0}this.scrollOffset=this.scrollOffset??(typeof this.options.initialOffset===`function`?this.options.initialOffset():this.options.initialOffset);return this.scrollOffset}")
                            _stmt_stack[-1].append(value_1057)
                            value_1058 = _Cell(False)
                            _stmt_stack[-1].append(value_1058)
                            value_1059 = _Cell(True)
                            _stmt_stack[-1].append(value_1059)
                            value_1060 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1060)
                            value_1061 = _Cell(value_1060)
                            _stmt_stack[-1].append(value_1061)
                            value_1062 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1062)
                            value_1063 = _Cell(value_1062)
                            _stmt_stack[-1].append(value_1063)
                            def value_1064(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1065 = capture0.get()
                                    value_1066 = _Cell(value_1065)
                                    value_1067 = capture1.get()
                                    value_1068 = _storage._copy_e18b50ad06c684(value_1067, True)
                                    value_1069 = _Cell(value_1068)
                                    return value_1064(value_1066, value_1069)
                                return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_14842___2f0362f93b), (state, capture0, capture1,))
                            value_1070 = _roots.keep(value_1064(value_1061, value_1063))
                            value_1071 = _Cell(value_1070)
                            _stmt_stack[-1].append(value_1071)
                            value_1072 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1055, value_1056, value_1057, value_1058, value_1059, value_1071)
                            _stmt_stack[-1].append(value_1072)
                            local_t2p_l3799_11c504223d_1072 = value_1072
                            _roots.scopes[-1].append(local_t2p_l3799_11c504223d_1072)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1074 = local_t2p_l3797_23bbb3c59a_1050
                            value_1075 = _Cell(value_1074)
                            _stmt_stack[-1].append(value_1075)
                            value_1076 = local_t2p_l3798_be457ca50d_1053
                            value_1077 = _Cell(value_1076)
                            _stmt_stack[-1].append(value_1077)
                            value_1078 = local_t2p_l3799_11c504223d_1072
                            value_1079 = _Cell(value_1078)
                            _stmt_stack[-1].append(value_1079)
                            value_1080 = _Cell(True)
                            _stmt_stack[-1].append(value_1080)
                            value_1081 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1075, value_1077, value_1079, value_1080)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1082 = local_t2p_l3799_11c504223d_1072
                        value_1083 = value_1082
                    value_1084 = _roots.keep(value_1083)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1085 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3800_3cfd08c112_1085 = value_1085
                        _roots.scopes[-1].append(local_t2p_l3800_3cfd08c112_1085)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1087 = "getMeasurementOptions"
                        value_1088 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1087,))
                        local_t2p_l3801_67aa01617e_1088 = value_1088
                        _roots.scopes[-1].append(local_t2p_l3801_67aa01617e_1088)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1090 = local_t2p_l3664_a724dc8c4a_2.get()
                            _stmt_stack[-1].append(value_1090)
                            value_1091 = _Cell(value_1090)
                            _stmt_stack[-1].append(value_1091)
                            value_1092 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1091)
                            _stmt_stack[-1].append(value_1092)
                            value_1093 = _Cell(value_1092)
                            _stmt_stack[-1].append(value_1093)
                            value_1094 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1094)
                            value_1095 = _Cell(value_1094)
                            _stmt_stack[-1].append(value_1095)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1096 = _Cell("")
                                    _stmt_stack[-1].append(value_1096)
                                    value_1097 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1097)
                                    value_1098 = _Cell("()=>[this.options.count,this.options.paddingStart,this.options.scrollMargin,this.options.getItemKey,this.options.enabled,this.options.lanes,this.options.laneAssignmentMode,this.options.gap]")
                                    _stmt_stack[-1].append(value_1098)
                                    value_1099 = _Cell(False)
                                    _stmt_stack[-1].append(value_1099)
                                    value_1100 = _Cell(True)
                                    _stmt_stack[-1].append(value_1100)
                                    value_1101 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1101)
                                    value_1102 = _Cell(value_1101)
                                    _stmt_stack[-1].append(value_1102)
                                    value_1103 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1103)
                                    value_1104 = _Cell(value_1103)
                                    _stmt_stack[-1].append(value_1104)
                                    def value_1105(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1106 = capture0.get()
                                            value_1107 = _Cell(value_1106)
                                            value_1108 = capture1.get()
                                            value_1109 = _storage._copy_e18b50ad06c684(value_1108, True)
                                            value_1110 = _Cell(value_1109)
                                            return value_1105(value_1107, value_1110)
                                        return _Function(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de, invoke, clone, state._function_code(unit_e68ed830658d.fn_chunk_react_virtual_mjs_t2p_call_15105___9868b9a3de), (state, capture0, capture1,))
                                    value_1111 = _roots.keep(value_1105(value_1102, value_1104))
                                    value_1112 = _Cell(value_1111)
                                    _stmt_stack[-1].append(value_1112)
                                    value_1113 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1096, value_1097, value_1098, value_1099, value_1100, value_1112)
                                    _stmt_stack[-1].append(value_1113)
                                    value_1114 = _Cell(value_1113)
                                    _stmt_stack[-1].append(value_1114)
                                    value_1115 = _Cell("")
                                    _stmt_stack[-1].append(value_1115)
                                    value_1116 = _Cell(8.0)
                                    _stmt_stack[-1].append(value_1116)
                                    value_1117 = _Cell("(count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap)=>{if(this.prevLanes!==void 0&&this.prevLanes!==lanes)this.lanesChangedFlag=true;this.prevLanes=lanes;this.pendingMin=null;return{count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap}}")
                                    _stmt_stack[-1].append(value_1117)
                                    value_1118 = _Cell(False)
                                    _stmt_stack[-1].append(value_1118)
                                    value_1119 = _Cell(True)
                                    _stmt_stack[-1].append(value_1119)
                                    value_1120 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1120)
                                    value_1121 = _Cell(value_1120)
                                    _stmt_stack[-1].append(value_1121)
                                    value_1122 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1122)
                                    value_1123 = _Cell(value_1122)
                                    _stmt_stack[-1].append(value_1123)
                                    def value_1124(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_15295___6914947b87(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1125 = capture0.get()
                                            value_1126 = _Cell(value_1125)
                                            value_1127 = capture1.get()
                                            value_1128 = _storage._copy_e18b50ad06c684(value_1127, True)
                                            value_1129 = _Cell(value_1128)
                                            return value_1124(value_1126, value_1129)
                                        return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_15295___6914947b87, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_15295___6914947b87), (state, capture0, capture1,))
                                    value_1130 = _roots.keep(value_1124(value_1121, value_1123))
                                    value_1131 = _Cell(value_1130)
                                    _stmt_stack[-1].append(value_1131)
                                    value_1132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1115, value_1116, value_1117, value_1118, value_1119, value_1131)
                                    _stmt_stack[-1].append(value_1132)
                                    value_1133 = _Cell(value_1132)
                                    _stmt_stack[-1].append(value_1133)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_1134)
                                            local_t2p_l3802_9a035e759e_1134 = value_1134
                                            _roots.scopes[-1].append(local_t2p_l3802_9a035e759e_1134)
                                        with _roots.heap.statement_context:
                                            value_1136 = local_t2p_l3802_9a035e759e_1134
                                            value_1137 = _Cell(value_1136)
                                            _stmt_stack[-1].append(value_1137)
                                            value_1138 = _Cell("key")
                                            _stmt_stack[-1].append(value_1138)
                                            value_1139 = False
                                            value_1140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1139,))
                                            _stmt_stack[-1].append(value_1140)
                                            value_1141 = _Cell(value_1140)
                                            _stmt_stack[-1].append(value_1141)
                                            value_1142 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1137, value_1138, value_1141)
                                        value_1143 = local_t2p_l3802_9a035e759e_1134
                                        value_1144 = value_1143
                                    value_1145 = _Cell(value_1144)
                                    _stmt_stack[-1].append(value_1145)
                                    value_1146 = _roots.keep(_Vector([value_1114, value_1133, value_1145], 3))
                                    local_t2p_l3803_409e33991c_1146 = _roots.bind(_Cell(value_1146))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1148 = _roots.keep(local_t2p_l3803_409e33991c_1146)
                                value_1149 = value_1148
                            value_1150 = _Cell(value_1149)
                            _stmt_stack[-1].append(value_1150)
                            value_1151 = _Cell("memo")
                            _stmt_stack[-1].append(value_1151)
                            value_1152 = _Cell(True)
                            _stmt_stack[-1].append(value_1152)
                            value_1153 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1093, value_1095, value_1150, value_1151, value_1152)
                            _stmt_stack[-1].append(value_1153)
                            local_t2p_l3804_9fb21ab27d_1153 = value_1153
                            _roots.scopes[-1].append(local_t2p_l3804_9fb21ab27d_1153)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1155 = local_t2p_l3800_3cfd08c112_1085
                            value_1156 = _Cell(value_1155)
                            _stmt_stack[-1].append(value_1156)
                            value_1157 = local_t2p_l3801_67aa01617e_1088
                            value_1158 = _Cell(value_1157)
                            _stmt_stack[-1].append(value_1158)
                            value_1159 = local_t2p_l3804_9fb21ab27d_1153
                            value_1160 = _Cell(value_1159)
                            _stmt_stack[-1].append(value_1160)
                            value_1161 = _Cell(True)
                            _stmt_stack[-1].append(value_1161)
                            value_1162 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1156, value_1158, value_1160, value_1161)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1163 = local_t2p_l3804_9fb21ab27d_1153
                        value_1164 = value_1163
                    value_1165 = _roots.keep(value_1164)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1166 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3805_5e3206696f_1166 = value_1166
                        _roots.scopes[-1].append(local_t2p_l3805_5e3206696f_1166)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1168 = "isIndexInRange"
                        value_1169 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1168,))
                        local_t2p_l3806_15eaeeb1c6_1169 = value_1169
                        _roots.scopes[-1].append(local_t2p_l3806_15eaeeb1c6_1169)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1171 = _Cell("")
                            _stmt_stack[-1].append(value_1171)
                            value_1172 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1172)
                            value_1173 = _Cell("index=>index>=0&&index<this.options.count")
                            _stmt_stack[-1].append(value_1173)
                            value_1174 = _Cell(False)
                            _stmt_stack[-1].append(value_1174)
                            value_1175 = _Cell(True)
                            _stmt_stack[-1].append(value_1175)
                            value_1176 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1176)
                            value_1177 = _Cell(value_1176)
                            _stmt_stack[-1].append(value_1177)
                            value_1178 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1178)
                            value_1179 = _Cell(value_1178)
                            _stmt_stack[-1].append(value_1179)
                            def value_1180(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1181 = capture0.get()
                                    value_1182 = _Cell(value_1181)
                                    value_1183 = capture1.get()
                                    value_1184 = _storage._copy_e18b50ad06c684(value_1183, True)
                                    value_1185 = _Cell(value_1184)
                                    return value_1180(value_1182, value_1185)
                                return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_15621___fca1819c10), (state, capture0, capture1,))
                            value_1186 = _roots.keep(value_1180(value_1177, value_1179))
                            value_1187 = _Cell(value_1186)
                            _stmt_stack[-1].append(value_1187)
                            value_1188 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1171, value_1172, value_1173, value_1174, value_1175, value_1187)
                            _stmt_stack[-1].append(value_1188)
                            local_t2p_l3807_27974be12e_1188 = value_1188
                            _roots.scopes[-1].append(local_t2p_l3807_27974be12e_1188)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1190 = local_t2p_l3805_5e3206696f_1166
                            value_1191 = _Cell(value_1190)
                            _stmt_stack[-1].append(value_1191)
                            value_1192 = local_t2p_l3806_15eaeeb1c6_1169
                            value_1193 = _Cell(value_1192)
                            _stmt_stack[-1].append(value_1193)
                            value_1194 = local_t2p_l3807_27974be12e_1188
                            value_1195 = _Cell(value_1194)
                            _stmt_stack[-1].append(value_1195)
                            value_1196 = _Cell(True)
                            _stmt_stack[-1].append(value_1196)
                            value_1197 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1191, value_1193, value_1195, value_1196)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1198 = local_t2p_l3807_27974be12e_1188
                        value_1199 = value_1198
                    value_1200 = _roots.keep(value_1199)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1201 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3808_832fb6602a_1201 = value_1201
                        _roots.scopes[-1].append(local_t2p_l3808_832fb6602a_1201)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1203 = "getMeasurements"
                        value_1204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1203,))
                        local_t2p_l3809_177c7c6a7e_1204 = value_1204
                        _roots.scopes[-1].append(local_t2p_l3809_177c7c6a7e_1204)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1206 = local_t2p_l3664_a724dc8c4a_2.get()
                            _stmt_stack[-1].append(value_1206)
                            value_1207 = _Cell(value_1206)
                            _stmt_stack[-1].append(value_1207)
                            value_1208 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1207)
                            _stmt_stack[-1].append(value_1208)
                            value_1209 = _Cell(value_1208)
                            _stmt_stack[-1].append(value_1209)
                            value_1210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1210)
                            value_1211 = _Cell(value_1210)
                            _stmt_stack[-1].append(value_1211)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1212 = _Cell("")
                                    _stmt_stack[-1].append(value_1212)
                                    value_1213 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1213)
                                    value_1214 = _Cell("()=>[this.getMeasurementOptions(),this.itemSizeCacheVersion]")
                                    _stmt_stack[-1].append(value_1214)
                                    value_1215 = _Cell(False)
                                    _stmt_stack[-1].append(value_1215)
                                    value_1216 = _Cell(True)
                                    _stmt_stack[-1].append(value_1216)
                                    value_1217 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1217)
                                    value_1218 = _Cell(value_1217)
                                    _stmt_stack[-1].append(value_1218)
                                    value_1219 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1219)
                                    value_1220 = _Cell(value_1219)
                                    _stmt_stack[-1].append(value_1220)
                                    def value_1221(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1222 = capture0.get()
                                            value_1223 = _Cell(value_1222)
                                            value_1224 = capture1.get()
                                            value_1225 = _storage._copy_e18b50ad06c684(value_1224, True)
                                            value_1226 = _Cell(value_1225)
                                            return value_1221(value_1223, value_1226)
                                        return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_15689___2002ffdfef), (state, capture0, capture1,))
                                    value_1227 = _roots.keep(value_1221(value_1218, value_1220))
                                    value_1228 = _Cell(value_1227)
                                    _stmt_stack[-1].append(value_1228)
                                    value_1229 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1212, value_1213, value_1214, value_1215, value_1216, value_1228)
                                    _stmt_stack[-1].append(value_1229)
                                    value_1230 = _Cell(value_1229)
                                    _stmt_stack[-1].append(value_1230)
                                    value_1231 = _Cell("")
                                    _stmt_stack[-1].append(value_1231)
                                    value_1232 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_1232)
                                    value_1233 = _Cell("({count,paddingStart,scrollMargin,getItemKey,enabled,lanes,laneAssignmentMode,gap},_itemSizeCacheVersion)=>{const itemSizeCache=this.itemSizeCache;if(!enabled){this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();return[]}if(this.laneAssignments.size>count){for(const index of this.laneAssignments.keys())if(index>=count)this.laneAssignments.delete(index)}if(this.lanesChangedFlag){this.lanesChangedFlag=false;this.lanesSettling=true;this.measurementsCache=[];this.itemSizeCache.clear();this.laneAssignments.clear();this.pendingMin=null}if(this.measurementsCache.length===0&&!this.lanesSettling){this.measurementsCache=this.options.initialMeasurementsCache;this.measurementsCache.forEach(item=>{this.itemSizeCache.set(item.key,item.size)})}const min=this.lanesSettling?0:this.pendingMin??0;this.pendingMin=null;if(this.lanesSettling&&this.measurementsCache.length===count)this.lanesSettling=false;if(lanes===1){const need=count*2;let flat=this._flatMeasurements;if(!flat||flat.length<need){const next=new Float64Array(need);if(flat&&min>0)next.set(flat.subarray(0,min*2));flat=next;this._flatMeasurements=flat}let runningStart;if(min===0)runningStart=paddingStart+scrollMargin;else{const prevIdx=min-1;runningStart=flat[prevIdx*2]+flat[prevIdx*2+1]+gap}for(let i=min;i<count;i++){const key=getItemKey(i);const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);flat[i*2]=runningStart;flat[i*2+1]=size;runningStart+=size+gap}const view=createLazyMeasurementsView(count,flat,getItemKey);this.measurementsCache=view;return view}const measurements=this.measurementsCache.slice(0,min);const laneLastIndex=new Array(lanes).fill(void 0);const laneEnds=new Float64Array(lanes);let filledLanes=0;for(let m=0;m<min;m++){const item=measurements[m];if(item){if(laneLastIndex[item.lane]===void 0)filledLanes++;laneLastIndex[item.lane]=m;laneEnds[item.lane]=item.end}}for(let i=min;i<count;i++){const key=getItemKey(i);const cachedLane=this.laneAssignments.get(i);let lane;let start;const shouldCacheLane=laneAssignmentMode===`estimate`||itemSizeCache.has(key);if(cachedLane!==void 0&&this.options.lanes>1){lane=cachedLane;const prevIndex=laneLastIndex[lane];const prevInLane=prevIndex!==void 0?measurements[prevIndex]:void 0;start=prevInLane?prevInLane.end+gap:paddingStart+scrollMargin}else if(filledLanes===lanes){let bestLane=0;let bestEnd=laneEnds[0];let bestIdx=laneLastIndex[0];for(let l=1;l<lanes;l++){const e=laneEnds[l];if(e<bestEnd||e===bestEnd&&laneLastIndex[l]<bestIdx){bestLane=l;bestEnd=e;bestIdx=laneLastIndex[l]}}lane=bestLane;start=bestEnd+gap;if(shouldCacheLane)this.laneAssignments.set(i,lane)}else{lane=i%this.options.lanes;start=paddingStart+scrollMargin;if(shouldCacheLane)this.laneAssignments.set(i,lane)}const measuredSize=itemSizeCache.get(key);const size=typeof measuredSize===`number`?measuredSize:this.options.estimateSize(i);const end=start+size;measurements[i]={index:i,start,size,end,key,lane};if(laneLastIndex[lane]===void 0)filledLanes++;laneLastIndex[lane]=i;laneEnds[lane]=end}this.measurementsCache=measurements;return measurements}")
                                    _stmt_stack[-1].append(value_1233)
                                    value_1234 = _Cell(False)
                                    _stmt_stack[-1].append(value_1234)
                                    value_1235 = _Cell(True)
                                    _stmt_stack[-1].append(value_1235)
                                    value_1236 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1236)
                                    value_1237 = _Cell(value_1236)
                                    _stmt_stack[-1].append(value_1237)
                                    value_1238 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1238)
                                    value_1239 = _Cell(value_1238)
                                    _stmt_stack[-1].append(value_1239)
                                    value_1240 = local_t2p_l3663_d4fa74798b_1.get()
                                    _stmt_stack[-1].append(value_1240)
                                    value_1241 = _Cell(value_1240)
                                    _stmt_stack[-1].append(value_1241)
                                    def value_1242(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_1243 = capture0.get()
                                            value_1244 = _Cell(value_1243)
                                            value_1245 = capture1.get()
                                            value_1246 = _storage._copy_e18b50ad06c684(value_1245, True)
                                            value_1247 = _Cell(value_1246)
                                            value_1248 = capture2.get()
                                            value_1249 = _Cell(value_1248)
                                            return value_1242(value_1244, value_1247, value_1249)
                                        return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_15750___9509e80b5a), (state, capture0, capture1, capture2,))
                                    value_1250 = _roots.keep(value_1242(value_1237, value_1239, value_1241))
                                    value_1251 = _Cell(value_1250)
                                    _stmt_stack[-1].append(value_1251)
                                    value_1252 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1231, value_1232, value_1233, value_1234, value_1235, value_1251)
                                    _stmt_stack[-1].append(value_1252)
                                    value_1253 = _Cell(value_1252)
                                    _stmt_stack[-1].append(value_1253)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1254 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_1254)
                                            local_t2p_l3810_4555cb7382_1254 = value_1254
                                            _roots.scopes[-1].append(local_t2p_l3810_4555cb7382_1254)
                                        with _roots.heap.statement_context:
                                            value_1256 = local_t2p_l3810_4555cb7382_1254
                                            value_1257 = _Cell(value_1256)
                                            _stmt_stack[-1].append(value_1257)
                                            value_1258 = _Cell("key")
                                            _stmt_stack[-1].append(value_1258)
                                            value_1259 = False
                                            value_1260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1259,))
                                            _stmt_stack[-1].append(value_1260)
                                            value_1261 = _Cell(value_1260)
                                            _stmt_stack[-1].append(value_1261)
                                            value_1262 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1257, value_1258, value_1261)
                                        with _roots.heap.statement_context:
                                            value_1263 = local_t2p_l3810_4555cb7382_1254
                                            value_1264 = _Cell(value_1263)
                                            _stmt_stack[-1].append(value_1264)
                                            value_1265 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1265)
                                            value_1266 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1266)
                                            value_1267 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_1267)
                                            value_1268 = _Cell("()=>this.options.debug")
                                            _stmt_stack[-1].append(value_1268)
                                            value_1269 = _Cell(False)
                                            _stmt_stack[-1].append(value_1269)
                                            value_1270 = _Cell(True)
                                            _stmt_stack[-1].append(value_1270)
                                            value_1271 = local_t2p_l3662_61f7a59b07_0.get()
                                            _stmt_stack[-1].append(value_1271)
                                            value_1272 = _Cell(value_1271)
                                            _stmt_stack[-1].append(value_1272)
                                            value_1273 = local_t2p_l3674_1a2dc82137_12.get()
                                            _stmt_stack[-1].append(value_1273)
                                            value_1274 = _Cell(value_1273)
                                            _stmt_stack[-1].append(value_1274)
                                            def value_1275(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_1276 = capture0.get()
                                                    value_1277 = _Cell(value_1276)
                                                    value_1278 = capture1.get()
                                                    value_1279 = _storage._copy_e18b50ad06c684(value_1278, True)
                                                    value_1280 = _Cell(value_1279)
                                                    return value_1275(value_1277, value_1280)
                                                return _Function(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95, invoke, clone, state._function_code(unit_aeda36f2ade4.fn_chunk_react_virtual_mjs_t2p_call_18921___97bf06ad95), (state, capture0, capture1,))
                                            value_1281 = _roots.keep(value_1275(value_1272, value_1274))
                                            value_1282 = _Cell(value_1281)
                                            _stmt_stack[-1].append(value_1282)
                                            value_1283 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1266, value_1267, value_1268, value_1269, value_1270, value_1282)
                                            _stmt_stack[-1].append(value_1283)
                                            value_1284 = _Cell(value_1283)
                                            _stmt_stack[-1].append(value_1284)
                                            value_1285 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1264, value_1265, value_1284)
                                        value_1286 = local_t2p_l3810_4555cb7382_1254
                                        value_1287 = value_1286
                                    value_1288 = _Cell(value_1287)
                                    _stmt_stack[-1].append(value_1288)
                                    value_1289 = _roots.keep(_Vector([value_1230, value_1253, value_1288], 3))
                                    local_t2p_l3811_3d0f0b9db5_1289 = _roots.bind(_Cell(value_1289))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1291 = _roots.keep(local_t2p_l3811_3d0f0b9db5_1289)
                                value_1292 = value_1291
                            value_1293 = _Cell(value_1292)
                            _stmt_stack[-1].append(value_1293)
                            value_1294 = _Cell("memo")
                            _stmt_stack[-1].append(value_1294)
                            value_1295 = _Cell(True)
                            _stmt_stack[-1].append(value_1295)
                            value_1296 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1209, value_1211, value_1293, value_1294, value_1295)
                            _stmt_stack[-1].append(value_1296)
                            local_t2p_l3812_909b6b106b_1296 = value_1296
                            _roots.scopes[-1].append(local_t2p_l3812_909b6b106b_1296)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1298 = local_t2p_l3808_832fb6602a_1201
                            value_1299 = _Cell(value_1298)
                            _stmt_stack[-1].append(value_1299)
                            value_1300 = local_t2p_l3809_177c7c6a7e_1204
                            value_1301 = _Cell(value_1300)
                            _stmt_stack[-1].append(value_1301)
                            value_1302 = local_t2p_l3812_909b6b106b_1296
                            value_1303 = _Cell(value_1302)
                            _stmt_stack[-1].append(value_1303)
                            value_1304 = _Cell(True)
                            _stmt_stack[-1].append(value_1304)
                            value_1305 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1299, value_1301, value_1303, value_1304)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1306 = local_t2p_l3812_909b6b106b_1296
                        value_1307 = value_1306
                    value_1308 = _roots.keep(value_1307)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1309 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3813_54c1e1b8cc_1309 = value_1309
                        _roots.scopes[-1].append(local_t2p_l3813_54c1e1b8cc_1309)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1311 = "calculateRange"
                        value_1312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1311,))
                        local_t2p_l3814_710ed1b332_1312 = value_1312
                        _roots.scopes[-1].append(local_t2p_l3814_710ed1b332_1312)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1314 = local_t2p_l3664_a724dc8c4a_2.get()
                            _stmt_stack[-1].append(value_1314)
                            value_1315 = _Cell(value_1314)
                            _stmt_stack[-1].append(value_1315)
                            value_1316 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1315)
                            _stmt_stack[-1].append(value_1316)
                            value_1317 = _Cell(value_1316)
                            _stmt_stack[-1].append(value_1317)
                            value_1318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1318)
                            value_1319 = _Cell(value_1318)
                            _stmt_stack[-1].append(value_1319)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1320 = _Cell("")
                                    _stmt_stack[-1].append(value_1320)
                                    value_1321 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1321)
                                    value_1322 = _Cell("()=>[this.getMeasurements(),this.getSize(),this.getScrollOffset(),this.options.lanes]")
                                    _stmt_stack[-1].append(value_1322)
                                    value_1323 = _Cell(False)
                                    _stmt_stack[-1].append(value_1323)
                                    value_1324 = _Cell(True)
                                    _stmt_stack[-1].append(value_1324)
                                    value_1325 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1325)
                                    value_1326 = _Cell(value_1325)
                                    _stmt_stack[-1].append(value_1326)
                                    value_1327 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1327)
                                    value_1328 = _Cell(value_1327)
                                    _stmt_stack[-1].append(value_1328)
                                    def value_1329(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1330 = capture0.get()
                                            value_1331 = _Cell(value_1330)
                                            value_1332 = capture1.get()
                                            value_1333 = _storage._copy_e18b50ad06c684(value_1332, True)
                                            value_1334 = _Cell(value_1333)
                                            return value_1329(value_1331, value_1334)
                                        return _Function(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96, invoke, clone, state._function_code(unit_f5afe0c4ff8d.fn_chunk_react_virtual_mjs_t2p_call_18971___6558afbe96), (state, capture0, capture1,))
                                    value_1335 = _roots.keep(value_1329(value_1326, value_1328))
                                    value_1336 = _Cell(value_1335)
                                    _stmt_stack[-1].append(value_1336)
                                    value_1337 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1320, value_1321, value_1322, value_1323, value_1324, value_1336)
                                    _stmt_stack[-1].append(value_1337)
                                    value_1338 = _Cell(value_1337)
                                    _stmt_stack[-1].append(value_1338)
                                    value_1339 = _Cell("")
                                    _stmt_stack[-1].append(value_1339)
                                    value_1340 = _Cell(4.0)
                                    _stmt_stack[-1].append(value_1340)
                                    value_1341 = _Cell("(measurements,outerSize,scrollOffset,lanes)=>{if(measurements.length===0||outerSize===0){this.range=null;return null}this.range=calculateRangeImpl(measurements,outerSize,scrollOffset,lanes,lanes===1&&this._flatMeasurements!=null?this._flatMeasurements:null);return this.range}")
                                    _stmt_stack[-1].append(value_1341)
                                    value_1342 = _Cell(False)
                                    _stmt_stack[-1].append(value_1342)
                                    value_1343 = _Cell(True)
                                    _stmt_stack[-1].append(value_1343)
                                    value_1344 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1344)
                                    value_1345 = _Cell(value_1344)
                                    _stmt_stack[-1].append(value_1345)
                                    value_1346 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1346)
                                    value_1347 = _Cell(value_1346)
                                    _stmt_stack[-1].append(value_1347)
                                    value_1348 = local_t2p_l3673_2db817e351_11.get()
                                    _stmt_stack[-1].append(value_1348)
                                    value_1349 = _Cell(value_1348)
                                    _stmt_stack[-1].append(value_1349)
                                    def value_1350(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_1351 = capture0.get()
                                            value_1352 = _Cell(value_1351)
                                            value_1353 = capture1.get()
                                            value_1354 = _storage._copy_e18b50ad06c684(value_1353, True)
                                            value_1355 = _Cell(value_1354)
                                            value_1356 = capture2.get()
                                            value_1357 = _Cell(value_1356)
                                            return value_1350(value_1352, value_1355, value_1357)
                                        return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_19057___84d6b13835), (state, capture0, capture1, capture2,))
                                    value_1358 = _roots.keep(value_1350(value_1345, value_1347, value_1349))
                                    value_1359 = _Cell(value_1358)
                                    _stmt_stack[-1].append(value_1359)
                                    value_1360 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1339, value_1340, value_1341, value_1342, value_1343, value_1359)
                                    _stmt_stack[-1].append(value_1360)
                                    value_1361 = _Cell(value_1360)
                                    _stmt_stack[-1].append(value_1361)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1362 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_1362)
                                            local_t2p_l3815_061a7e1381_1362 = value_1362
                                            _roots.scopes[-1].append(local_t2p_l3815_061a7e1381_1362)
                                        with _roots.heap.statement_context:
                                            value_1364 = local_t2p_l3815_061a7e1381_1362
                                            value_1365 = _Cell(value_1364)
                                            _stmt_stack[-1].append(value_1365)
                                            value_1366 = _Cell("key")
                                            _stmt_stack[-1].append(value_1366)
                                            value_1367 = False
                                            value_1368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1367,))
                                            _stmt_stack[-1].append(value_1368)
                                            value_1369 = _Cell(value_1368)
                                            _stmt_stack[-1].append(value_1369)
                                            value_1370 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1365, value_1366, value_1369)
                                        with _roots.heap.statement_context:
                                            value_1371 = local_t2p_l3815_061a7e1381_1362
                                            value_1372 = _Cell(value_1371)
                                            _stmt_stack[-1].append(value_1372)
                                            value_1373 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1373)
                                            value_1374 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1374)
                                            value_1375 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_1375)
                                            value_1376 = _Cell("()=>this.options.debug")
                                            _stmt_stack[-1].append(value_1376)
                                            value_1377 = _Cell(False)
                                            _stmt_stack[-1].append(value_1377)
                                            value_1378 = _Cell(True)
                                            _stmt_stack[-1].append(value_1378)
                                            value_1379 = local_t2p_l3662_61f7a59b07_0.get()
                                            _stmt_stack[-1].append(value_1379)
                                            value_1380 = _Cell(value_1379)
                                            _stmt_stack[-1].append(value_1380)
                                            value_1381 = local_t2p_l3674_1a2dc82137_12.get()
                                            _stmt_stack[-1].append(value_1381)
                                            value_1382 = _Cell(value_1381)
                                            _stmt_stack[-1].append(value_1382)
                                            def value_1383(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_1384 = capture0.get()
                                                    value_1385 = _Cell(value_1384)
                                                    value_1386 = capture1.get()
                                                    value_1387 = _storage._copy_e18b50ad06c684(value_1386, True)
                                                    value_1388 = _Cell(value_1387)
                                                    return value_1383(value_1385, value_1388)
                                                return _Function(fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_19351___4ad6f2dc02), (state, capture0, capture1,))
                                            value_1389 = _roots.keep(value_1383(value_1380, value_1382))
                                            value_1390 = _Cell(value_1389)
                                            _stmt_stack[-1].append(value_1390)
                                            value_1391 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1374, value_1375, value_1376, value_1377, value_1378, value_1390)
                                            _stmt_stack[-1].append(value_1391)
                                            value_1392 = _Cell(value_1391)
                                            _stmt_stack[-1].append(value_1392)
                                            value_1393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1372, value_1373, value_1392)
                                        value_1394 = local_t2p_l3815_061a7e1381_1362
                                        value_1395 = value_1394
                                    value_1396 = _Cell(value_1395)
                                    _stmt_stack[-1].append(value_1396)
                                    value_1397 = _roots.keep(_Vector([value_1338, value_1361, value_1396], 3))
                                    local_t2p_l3816_4c6bffbc8e_1397 = _roots.bind(_Cell(value_1397))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1399 = _roots.keep(local_t2p_l3816_4c6bffbc8e_1397)
                                value_1400 = value_1399
                            value_1401 = _Cell(value_1400)
                            _stmt_stack[-1].append(value_1401)
                            value_1402 = _Cell("memo")
                            _stmt_stack[-1].append(value_1402)
                            value_1403 = _Cell(True)
                            _stmt_stack[-1].append(value_1403)
                            value_1404 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1317, value_1319, value_1401, value_1402, value_1403)
                            _stmt_stack[-1].append(value_1404)
                            local_t2p_l3817_5b2c6e5578_1404 = value_1404
                            _roots.scopes[-1].append(local_t2p_l3817_5b2c6e5578_1404)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1406 = local_t2p_l3813_54c1e1b8cc_1309
                            value_1407 = _Cell(value_1406)
                            _stmt_stack[-1].append(value_1407)
                            value_1408 = local_t2p_l3814_710ed1b332_1312
                            value_1409 = _Cell(value_1408)
                            _stmt_stack[-1].append(value_1409)
                            value_1410 = local_t2p_l3817_5b2c6e5578_1404
                            value_1411 = _Cell(value_1410)
                            _stmt_stack[-1].append(value_1411)
                            value_1412 = _Cell(True)
                            _stmt_stack[-1].append(value_1412)
                            value_1413 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1407, value_1409, value_1411, value_1412)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1414 = local_t2p_l3817_5b2c6e5578_1404
                        value_1415 = value_1414
                    value_1416 = _roots.keep(value_1415)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1417 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3818_13fe1df2a7_1417 = value_1417
                        _roots.scopes[-1].append(local_t2p_l3818_13fe1df2a7_1417)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1419 = "getVirtualIndexes"
                        value_1420 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1419,))
                        local_t2p_l3819_ca2b5f0600_1420 = value_1420
                        _roots.scopes[-1].append(local_t2p_l3819_ca2b5f0600_1420)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1422 = local_t2p_l3664_a724dc8c4a_2.get()
                            _stmt_stack[-1].append(value_1422)
                            value_1423 = _Cell(value_1422)
                            _stmt_stack[-1].append(value_1423)
                            value_1424 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1423)
                            _stmt_stack[-1].append(value_1424)
                            value_1425 = _Cell(value_1424)
                            _stmt_stack[-1].append(value_1425)
                            value_1426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1426)
                            value_1427 = _Cell(value_1426)
                            _stmt_stack[-1].append(value_1427)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1428 = _Cell("")
                                    _stmt_stack[-1].append(value_1428)
                                    value_1429 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1429)
                                    value_1430 = _Cell("()=>{let startIndex=null;let endIndex=null;const range=this.calculateRange();if(range){startIndex=range.startIndex;endIndex=range.endIndex}this.maybeNotify.updateDeps([this.isScrolling,startIndex,endIndex]);return[this.options.rangeExtractor,this.options.overscan,this.options.count,startIndex,endIndex]}")
                                    _stmt_stack[-1].append(value_1430)
                                    value_1431 = _Cell(False)
                                    _stmt_stack[-1].append(value_1431)
                                    value_1432 = _Cell(True)
                                    _stmt_stack[-1].append(value_1432)
                                    value_1433 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1433)
                                    value_1434 = _Cell(value_1433)
                                    _stmt_stack[-1].append(value_1434)
                                    value_1435 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1435)
                                    value_1436 = _Cell(value_1435)
                                    _stmt_stack[-1].append(value_1436)
                                    def value_1437(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1438 = capture0.get()
                                            value_1439 = _Cell(value_1438)
                                            value_1440 = capture1.get()
                                            value_1441 = _storage._copy_e18b50ad06c684(value_1440, True)
                                            value_1442 = _Cell(value_1441)
                                            return value_1437(value_1439, value_1442)
                                        return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_19404___610e141938), (state, capture0, capture1,))
                                    value_1443 = _roots.keep(value_1437(value_1434, value_1436))
                                    value_1444 = _Cell(value_1443)
                                    _stmt_stack[-1].append(value_1444)
                                    value_1445 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1428, value_1429, value_1430, value_1431, value_1432, value_1444)
                                    _stmt_stack[-1].append(value_1445)
                                    value_1446 = _Cell(value_1445)
                                    _stmt_stack[-1].append(value_1446)
                                    value_1447 = _Cell("")
                                    _stmt_stack[-1].append(value_1447)
                                    value_1448 = _Cell(5.0)
                                    _stmt_stack[-1].append(value_1448)
                                    value_1449 = _Cell("(rangeExtractor,overscan,count,startIndex,endIndex)=>{return startIndex===null||endIndex===null?[]:rangeExtractor({startIndex,endIndex,overscan,count})}")
                                    _stmt_stack[-1].append(value_1449)
                                    value_1450 = _Cell(False)
                                    _stmt_stack[-1].append(value_1450)
                                    value_1451 = _Cell(True)
                                    _stmt_stack[-1].append(value_1451)
                                    value_1452 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1452)
                                    value_1453 = _Cell(value_1452)
                                    _stmt_stack[-1].append(value_1453)
                                    def value_1454(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1455 = capture0.get()
                                            value_1456 = _Cell(value_1455)
                                            return value_1454(value_1456)
                                        return _Function(fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_19709___e0bfe17767), (state, capture0,))
                                    value_1457 = _roots.keep(value_1454(value_1453))
                                    value_1458 = _Cell(value_1457)
                                    _stmt_stack[-1].append(value_1458)
                                    value_1459 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1447, value_1448, value_1449, value_1450, value_1451, value_1458)
                                    _stmt_stack[-1].append(value_1459)
                                    value_1460 = _Cell(value_1459)
                                    _stmt_stack[-1].append(value_1460)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1461 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_1461)
                                            local_t2p_l3820_81a148516e_1461 = value_1461
                                            _roots.scopes[-1].append(local_t2p_l3820_81a148516e_1461)
                                        with _roots.heap.statement_context:
                                            value_1463 = local_t2p_l3820_81a148516e_1461
                                            value_1464 = _Cell(value_1463)
                                            _stmt_stack[-1].append(value_1464)
                                            value_1465 = _Cell("key")
                                            _stmt_stack[-1].append(value_1465)
                                            value_1466 = False
                                            value_1467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1466,))
                                            _stmt_stack[-1].append(value_1467)
                                            value_1468 = _Cell(value_1467)
                                            _stmt_stack[-1].append(value_1468)
                                            value_1469 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1464, value_1465, value_1468)
                                        with _roots.heap.statement_context:
                                            value_1470 = local_t2p_l3820_81a148516e_1461
                                            value_1471 = _Cell(value_1470)
                                            _stmt_stack[-1].append(value_1471)
                                            value_1472 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1472)
                                            value_1473 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1473)
                                            value_1474 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_1474)
                                            value_1475 = _Cell("()=>this.options.debug")
                                            _stmt_stack[-1].append(value_1475)
                                            value_1476 = _Cell(False)
                                            _stmt_stack[-1].append(value_1476)
                                            value_1477 = _Cell(True)
                                            _stmt_stack[-1].append(value_1477)
                                            value_1478 = local_t2p_l3662_61f7a59b07_0.get()
                                            _stmt_stack[-1].append(value_1478)
                                            value_1479 = _Cell(value_1478)
                                            _stmt_stack[-1].append(value_1479)
                                            value_1480 = local_t2p_l3674_1a2dc82137_12.get()
                                            _stmt_stack[-1].append(value_1480)
                                            value_1481 = _Cell(value_1480)
                                            _stmt_stack[-1].append(value_1481)
                                            def value_1482(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_1483 = capture0.get()
                                                    value_1484 = _Cell(value_1483)
                                                    value_1485 = capture1.get()
                                                    value_1486 = _storage._copy_e18b50ad06c684(value_1485, True)
                                                    value_1487 = _Cell(value_1486)
                                                    return value_1482(value_1484, value_1487)
                                                return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19879___de328ef9c1), (state, capture0, capture1,))
                                            value_1488 = _roots.keep(value_1482(value_1479, value_1481))
                                            value_1489 = _Cell(value_1488)
                                            _stmt_stack[-1].append(value_1489)
                                            value_1490 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1473, value_1474, value_1475, value_1476, value_1477, value_1489)
                                            _stmt_stack[-1].append(value_1490)
                                            value_1491 = _Cell(value_1490)
                                            _stmt_stack[-1].append(value_1491)
                                            value_1492 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1471, value_1472, value_1491)
                                        value_1493 = local_t2p_l3820_81a148516e_1461
                                        value_1494 = value_1493
                                    value_1495 = _Cell(value_1494)
                                    _stmt_stack[-1].append(value_1495)
                                    value_1496 = _roots.keep(_Vector([value_1446, value_1460, value_1495], 3))
                                    local_t2p_l3821_146beb81b8_1496 = _roots.bind(_Cell(value_1496))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1498 = _roots.keep(local_t2p_l3821_146beb81b8_1496)
                                value_1499 = value_1498
                            value_1500 = _Cell(value_1499)
                            _stmt_stack[-1].append(value_1500)
                            value_1501 = _Cell("memo")
                            _stmt_stack[-1].append(value_1501)
                            value_1502 = _Cell(True)
                            _stmt_stack[-1].append(value_1502)
                            value_1503 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1425, value_1427, value_1500, value_1501, value_1502)
                            _stmt_stack[-1].append(value_1503)
                            local_t2p_l3822_cb7d409f9c_1503 = value_1503
                            _roots.scopes[-1].append(local_t2p_l3822_cb7d409f9c_1503)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1505 = local_t2p_l3818_13fe1df2a7_1417
                            value_1506 = _Cell(value_1505)
                            _stmt_stack[-1].append(value_1506)
                            value_1507 = local_t2p_l3819_ca2b5f0600_1420
                            value_1508 = _Cell(value_1507)
                            _stmt_stack[-1].append(value_1508)
                            value_1509 = local_t2p_l3822_cb7d409f9c_1503
                            value_1510 = _Cell(value_1509)
                            _stmt_stack[-1].append(value_1510)
                            value_1511 = _Cell(True)
                            _stmt_stack[-1].append(value_1511)
                            value_1512 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1506, value_1508, value_1510, value_1511)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1513 = local_t2p_l3822_cb7d409f9c_1503
                        value_1514 = value_1513
                    value_1515 = _roots.keep(value_1514)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1516 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3823_6887b9461c_1516 = value_1516
                        _roots.scopes[-1].append(local_t2p_l3823_6887b9461c_1516)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1518 = "indexFromElement"
                        value_1519 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1518,))
                        local_t2p_l3824_a277c311b8_1519 = value_1519
                        _roots.scopes[-1].append(local_t2p_l3824_a277c311b8_1519)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1521 = _Cell("")
                            _stmt_stack[-1].append(value_1521)
                            value_1522 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1522)
                            value_1523 = _Cell("node=>{const attributeName=this.options.indexAttribute;const indexStr=node.getAttribute(attributeName);if(!indexStr){console.warn(`Missing attribute name '${attributeName}={index}' on measured element.`);return-1}return parseInt(indexStr,10)}")
                            _stmt_stack[-1].append(value_1523)
                            value_1524 = _Cell(False)
                            _stmt_stack[-1].append(value_1524)
                            value_1525 = _Cell(True)
                            _stmt_stack[-1].append(value_1525)
                            value_1526 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1526)
                            value_1527 = _Cell(value_1526)
                            _stmt_stack[-1].append(value_1527)
                            value_1528 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1528)
                            value_1529 = _Cell(value_1528)
                            _stmt_stack[-1].append(value_1529)
                            def value_1530(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1531 = capture0.get()
                                    value_1532 = _Cell(value_1531)
                                    value_1533 = capture1.get()
                                    value_1534 = _storage._copy_e18b50ad06c684(value_1533, True)
                                    value_1535 = _Cell(value_1534)
                                    return value_1530(value_1532, value_1535)
                                return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_19926___2be099e011), (state, capture0, capture1,))
                            value_1536 = _roots.keep(value_1530(value_1527, value_1529))
                            value_1537 = _Cell(value_1536)
                            _stmt_stack[-1].append(value_1537)
                            value_1538 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1521, value_1522, value_1523, value_1524, value_1525, value_1537)
                            _stmt_stack[-1].append(value_1538)
                            local_t2p_l3825_5ebcbcdda4_1538 = value_1538
                            _roots.scopes[-1].append(local_t2p_l3825_5ebcbcdda4_1538)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1540 = local_t2p_l3823_6887b9461c_1516
                            value_1541 = _Cell(value_1540)
                            _stmt_stack[-1].append(value_1541)
                            value_1542 = local_t2p_l3824_a277c311b8_1519
                            value_1543 = _Cell(value_1542)
                            _stmt_stack[-1].append(value_1543)
                            value_1544 = local_t2p_l3825_5ebcbcdda4_1538
                            value_1545 = _Cell(value_1544)
                            _stmt_stack[-1].append(value_1545)
                            value_1546 = _Cell(True)
                            _stmt_stack[-1].append(value_1546)
                            value_1547 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1541, value_1543, value_1545, value_1546)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1548 = local_t2p_l3825_5ebcbcdda4_1538
                        value_1549 = value_1548
                    value_1550 = _roots.keep(value_1549)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1551 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3826_5c914413ce_1551 = value_1551
                        _roots.scopes[-1].append(local_t2p_l3826_5c914413ce_1551)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1553 = "shouldMeasureDuringScroll"
                        value_1554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1553,))
                        local_t2p_l3827_ad535620fe_1554 = value_1554
                        _roots.scopes[-1].append(local_t2p_l3827_ad535620fe_1554)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1556 = _Cell("")
                            _stmt_stack[-1].append(value_1556)
                            value_1557 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1557)
                            value_1558 = _Cell("index=>{var _a;if(!this.scrollState||this.scrollState.behavior!==`smooth`)return true;const scrollIndex=this.scrollState.index??((_a=this.getVirtualItemForOffset(this.scrollState.lastTargetOffset))==null?void 0:_a.index);if(scrollIndex!==void 0&&this.range){const bufferSize=Math.max(this.options.overscan,Math.ceil((this.range.endIndex-this.range.startIndex)/2));const minIndex=Math.max(0,scrollIndex-bufferSize);const maxIndex=Math.min(this.options.count-1,scrollIndex+bufferSize);return index>=minIndex&&index<=maxIndex}return true}")
                            _stmt_stack[-1].append(value_1558)
                            value_1559 = _Cell(False)
                            _stmt_stack[-1].append(value_1559)
                            value_1560 = _Cell(True)
                            _stmt_stack[-1].append(value_1560)
                            value_1561 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1561)
                            value_1562 = _Cell(value_1561)
                            _stmt_stack[-1].append(value_1562)
                            value_1563 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1563)
                            value_1564 = _Cell(value_1563)
                            _stmt_stack[-1].append(value_1564)
                            def value_1565(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1566 = capture0.get()
                                    value_1567 = _Cell(value_1566)
                                    value_1568 = capture1.get()
                                    value_1569 = _storage._copy_e18b50ad06c684(value_1568, True)
                                    value_1570 = _Cell(value_1569)
                                    return value_1565(value_1567, value_1570)
                                return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_20200___302e99b662), (state, capture0, capture1,))
                            value_1571 = _roots.keep(value_1565(value_1562, value_1564))
                            value_1572 = _Cell(value_1571)
                            _stmt_stack[-1].append(value_1572)
                            value_1573 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1556, value_1557, value_1558, value_1559, value_1560, value_1572)
                            _stmt_stack[-1].append(value_1573)
                            local_t2p_l3828_e5aa75ccfc_1573 = value_1573
                            _roots.scopes[-1].append(local_t2p_l3828_e5aa75ccfc_1573)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1575 = local_t2p_l3826_5c914413ce_1551
                            value_1576 = _Cell(value_1575)
                            _stmt_stack[-1].append(value_1576)
                            value_1577 = local_t2p_l3827_ad535620fe_1554
                            value_1578 = _Cell(value_1577)
                            _stmt_stack[-1].append(value_1578)
                            value_1579 = local_t2p_l3828_e5aa75ccfc_1573
                            value_1580 = _Cell(value_1579)
                            _stmt_stack[-1].append(value_1580)
                            value_1581 = _Cell(True)
                            _stmt_stack[-1].append(value_1581)
                            value_1582 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1576, value_1578, value_1580, value_1581)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1583 = local_t2p_l3828_e5aa75ccfc_1573
                        value_1584 = value_1583
                    value_1585 = _roots.keep(value_1584)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1586 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3829_357f39158a_1586 = value_1586
                        _roots.scopes[-1].append(local_t2p_l3829_357f39158a_1586)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1588 = "measureElement"
                        value_1589 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1588,))
                        local_t2p_l3830_ba5cab9088_1589 = value_1589
                        _roots.scopes[-1].append(local_t2p_l3830_ba5cab9088_1589)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1591 = _Cell("")
                            _stmt_stack[-1].append(value_1591)
                            value_1592 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1592)
                            value_1593 = _Cell("node=>{if(!node){this.elementsCache.forEach((cached,key2)=>{if(!cached.isConnected){this.observer.unobserve(cached);this.elementsCache.delete(key2)}});return}const index=this.indexFromElement(node);if(!this.isIndexInRange(index))return;const key=this.options.getItemKey(index);const prevNode=this.elementsCache.get(key);if(prevNode!==node){if(prevNode)this.observer.unobserve(prevNode);this.observer.observe(node);this.elementsCache.set(key,node)}if((!this.isScrolling||this.scrollState)&&this.shouldMeasureDuringScroll(index))this.resizeItem(index,this.options.measureElement(node,void 0,this))}")
                            _stmt_stack[-1].append(value_1593)
                            value_1594 = _Cell(False)
                            _stmt_stack[-1].append(value_1594)
                            value_1595 = _Cell(True)
                            _stmt_stack[-1].append(value_1595)
                            value_1596 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1596)
                            value_1597 = _Cell(value_1596)
                            _stmt_stack[-1].append(value_1597)
                            value_1598 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1598)
                            value_1599 = _Cell(value_1598)
                            _stmt_stack[-1].append(value_1599)
                            def value_1600(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1601 = capture0.get()
                                    value_1602 = _Cell(value_1601)
                                    value_1603 = capture1.get()
                                    value_1604 = _storage._copy_e18b50ad06c684(value_1603, True)
                                    value_1605 = _Cell(value_1604)
                                    return value_1600(value_1602, value_1605)
                                return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_20756___d88302170f), (state, capture0, capture1,))
                            value_1606 = _roots.keep(value_1600(value_1597, value_1599))
                            value_1607 = _Cell(value_1606)
                            _stmt_stack[-1].append(value_1607)
                            value_1608 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1591, value_1592, value_1593, value_1594, value_1595, value_1607)
                            _stmt_stack[-1].append(value_1608)
                            local_t2p_l3831_30659a8606_1608 = value_1608
                            _roots.scopes[-1].append(local_t2p_l3831_30659a8606_1608)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1610 = local_t2p_l3829_357f39158a_1586
                            value_1611 = _Cell(value_1610)
                            _stmt_stack[-1].append(value_1611)
                            value_1612 = local_t2p_l3830_ba5cab9088_1589
                            value_1613 = _Cell(value_1612)
                            _stmt_stack[-1].append(value_1613)
                            value_1614 = local_t2p_l3831_30659a8606_1608
                            value_1615 = _Cell(value_1614)
                            _stmt_stack[-1].append(value_1615)
                            value_1616 = _Cell(True)
                            _stmt_stack[-1].append(value_1616)
                            value_1617 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1611, value_1613, value_1615, value_1616)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1618 = local_t2p_l3831_30659a8606_1608
                        value_1619 = value_1618
                    value_1620 = _roots.keep(value_1619)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1621 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3832_6dbea898f8_1621 = value_1621
                        _roots.scopes[-1].append(local_t2p_l3832_6dbea898f8_1621)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1623 = "resizeItem"
                        value_1624 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1623,))
                        local_t2p_l3833_f8543982f4_1624 = value_1624
                        _roots.scopes[-1].append(local_t2p_l3833_f8543982f4_1624)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1626 = _Cell("")
                            _stmt_stack[-1].append(value_1626)
                            value_1627 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1627)
                            value_1628 = _Cell("(index,size)=>{var _a,_b;if(!this.isIndexInRange(index))return;let cachedSize;let itemStart;let key;const flat=this._flatMeasurements;if(this.options.lanes===1&&flat!==null){key=this.options.getItemKey(index);itemStart=flat[index*2];cachedSize=flat[index*2+1]}else{const item=this.measurementsCache[index];if(!item)return;key=item.key;itemStart=item.start;cachedSize=item.size}const itemSize=this.itemSizeCache.get(key)??cachedSize;const delta=size-itemSize;if(delta!==0){const wasAtEnd=this.options.anchorTo===`end`&&((_a=this.scrollState)==null?void 0:_a.behavior)!==`smooth`&&this.getVirtualDistanceFromEnd()<=this.options.scrollEndThreshold;const prevTotalSize=wasAtEnd?this.getTotalSize():0;const scrollOffsetWithAdj=this.getScrollOffset()+this.scrollAdjustments;const defaultShouldAdjust=!this.itemSizeCache.has(key)?itemStart<scrollOffsetWithAdj:itemStart+itemSize<=scrollOffsetWithAdj&&this.scrollDirection!==`backward`;const shouldAdjustScroll=((_b=this.scrollState)==null?void 0:_b.behavior)!==`smooth`&&(this.shouldAdjustScrollPositionOnItemSizeChange!==void 0?this.shouldAdjustScrollPositionOnItemSizeChange(this.measurementsCache[index]??{index,key,start:itemStart,size:cachedSize,end:itemStart+cachedSize,lane:0},delta,this):defaultShouldAdjust);if(this.pendingMin===null||index<this.pendingMin)this.pendingMin=index;this.itemSizeCache.set(key,size);this.itemSizeCacheVersion++;let adjustedSync=false;if(wasAtEnd)adjustedSync=this.applyScrollAdjustment(this.getTotalSize()-prevTotalSize);else if(shouldAdjustScroll)adjustedSync=this.applyScrollAdjustment(delta);this.notify(adjustedSync)}}")
                            _stmt_stack[-1].append(value_1628)
                            value_1629 = _Cell(False)
                            _stmt_stack[-1].append(value_1629)
                            value_1630 = _Cell(True)
                            _stmt_stack[-1].append(value_1630)
                            value_1631 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1631)
                            value_1632 = _Cell(value_1631)
                            _stmt_stack[-1].append(value_1632)
                            value_1633 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1633)
                            value_1634 = _Cell(value_1633)
                            _stmt_stack[-1].append(value_1634)
                            def value_1635(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1636 = capture0.get()
                                    value_1637 = _Cell(value_1636)
                                    value_1638 = capture1.get()
                                    value_1639 = _storage._copy_e18b50ad06c684(value_1638, True)
                                    value_1640 = _Cell(value_1639)
                                    return value_1635(value_1637, value_1640)
                                return _Function(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4, invoke, clone, state._function_code(unit_8e3a9c397fa9.fn_chunk_react_virtual_mjs_t2p_call_21369___a1c54be0a4), (state, capture0, capture1,))
                            value_1641 = _roots.keep(value_1635(value_1632, value_1634))
                            value_1642 = _Cell(value_1641)
                            _stmt_stack[-1].append(value_1642)
                            value_1643 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1626, value_1627, value_1628, value_1629, value_1630, value_1642)
                            _stmt_stack[-1].append(value_1643)
                            local_t2p_l3834_c17f036fa3_1643 = value_1643
                            _roots.scopes[-1].append(local_t2p_l3834_c17f036fa3_1643)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1645 = local_t2p_l3832_6dbea898f8_1621
                            value_1646 = _Cell(value_1645)
                            _stmt_stack[-1].append(value_1646)
                            value_1647 = local_t2p_l3833_f8543982f4_1624
                            value_1648 = _Cell(value_1647)
                            _stmt_stack[-1].append(value_1648)
                            value_1649 = local_t2p_l3834_c17f036fa3_1643
                            value_1650 = _Cell(value_1649)
                            _stmt_stack[-1].append(value_1650)
                            value_1651 = _Cell(True)
                            _stmt_stack[-1].append(value_1651)
                            value_1652 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1646, value_1648, value_1650, value_1651)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1653 = local_t2p_l3834_c17f036fa3_1643
                        value_1654 = value_1653
                    value_1655 = _roots.keep(value_1654)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1656 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3835_f0ac87b23f_1656 = value_1656
                        _roots.scopes[-1].append(local_t2p_l3835_f0ac87b23f_1656)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1658 = "getVirtualItems"
                        value_1659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1658,))
                        local_t2p_l3836_7d9bdd5550_1659 = value_1659
                        _roots.scopes[-1].append(local_t2p_l3836_7d9bdd5550_1659)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1661 = local_t2p_l3664_a724dc8c4a_2.get()
                            _stmt_stack[-1].append(value_1661)
                            value_1662 = _Cell(value_1661)
                            _stmt_stack[-1].append(value_1662)
                            value_1663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1662)
                            _stmt_stack[-1].append(value_1663)
                            value_1664 = _Cell(value_1663)
                            _stmt_stack[-1].append(value_1664)
                            value_1665 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_1665)
                            value_1666 = _Cell(value_1665)
                            _stmt_stack[-1].append(value_1666)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1667 = _Cell("")
                                    _stmt_stack[-1].append(value_1667)
                                    value_1668 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1668)
                                    value_1669 = _Cell("()=>[this.getVirtualIndexes(),this.getMeasurements()]")
                                    _stmt_stack[-1].append(value_1669)
                                    value_1670 = _Cell(False)
                                    _stmt_stack[-1].append(value_1670)
                                    value_1671 = _Cell(True)
                                    _stmt_stack[-1].append(value_1671)
                                    value_1672 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1672)
                                    value_1673 = _Cell(value_1672)
                                    _stmt_stack[-1].append(value_1673)
                                    value_1674 = local_t2p_l3674_1a2dc82137_12.get()
                                    _stmt_stack[-1].append(value_1674)
                                    value_1675 = _Cell(value_1674)
                                    _stmt_stack[-1].append(value_1675)
                                    def value_1676(capture0, capture1):
                                        def invoke(argument2, argument3, argument4, argument5):
                                            return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                        def clone():
                                            value_1677 = capture0.get()
                                            value_1678 = _Cell(value_1677)
                                            value_1679 = capture1.get()
                                            value_1680 = _storage._copy_e18b50ad06c684(value_1679, True)
                                            value_1681 = _Cell(value_1680)
                                            return value_1676(value_1678, value_1681)
                                        return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_22999___e233dc7019), (state, capture0, capture1,))
                                    value_1682 = _roots.keep(value_1676(value_1673, value_1675))
                                    value_1683 = _Cell(value_1682)
                                    _stmt_stack[-1].append(value_1683)
                                    value_1684 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1667, value_1668, value_1669, value_1670, value_1671, value_1683)
                                    _stmt_stack[-1].append(value_1684)
                                    value_1685 = _Cell(value_1684)
                                    _stmt_stack[-1].append(value_1685)
                                    value_1686 = _Cell("")
                                    _stmt_stack[-1].append(value_1686)
                                    value_1687 = _Cell(2.0)
                                    _stmt_stack[-1].append(value_1687)
                                    value_1688 = _Cell("(indexes,measurements)=>{const virtualItems=[];for(let k=0,len=indexes.length;k<len;k++){const measurement=measurements[indexes[k]];virtualItems.push(measurement)}return virtualItems}")
                                    _stmt_stack[-1].append(value_1688)
                                    value_1689 = _Cell(False)
                                    _stmt_stack[-1].append(value_1689)
                                    value_1690 = _Cell(True)
                                    _stmt_stack[-1].append(value_1690)
                                    value_1691 = local_t2p_l3662_61f7a59b07_0.get()
                                    _stmt_stack[-1].append(value_1691)
                                    value_1692 = _Cell(value_1691)
                                    _stmt_stack[-1].append(value_1692)
                                    def value_1693(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23053___8aabe651b1(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_1694 = capture0.get()
                                            value_1695 = _Cell(value_1694)
                                            return value_1693(value_1695)
                                        return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23053___8aabe651b1, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_23053___8aabe651b1), (state, capture0,))
                                    value_1696 = _roots.keep(value_1693(value_1692))
                                    value_1697 = _Cell(value_1696)
                                    _stmt_stack[-1].append(value_1697)
                                    value_1698 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1686, value_1687, value_1688, value_1689, value_1690, value_1697)
                                    _stmt_stack[-1].append(value_1698)
                                    value_1699 = _Cell(value_1698)
                                    _stmt_stack[-1].append(value_1699)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1700 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_1700)
                                            local_t2p_l3837_a4ca136f03_1700 = value_1700
                                            _roots.scopes[-1].append(local_t2p_l3837_a4ca136f03_1700)
                                        with _roots.heap.statement_context:
                                            value_1702 = local_t2p_l3837_a4ca136f03_1700
                                            value_1703 = _Cell(value_1702)
                                            _stmt_stack[-1].append(value_1703)
                                            value_1704 = _Cell("key")
                                            _stmt_stack[-1].append(value_1704)
                                            value_1705 = False
                                            value_1706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1705,))
                                            _stmt_stack[-1].append(value_1706)
                                            value_1707 = _Cell(value_1706)
                                            _stmt_stack[-1].append(value_1707)
                                            value_1708 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1703, value_1704, value_1707)
                                        with _roots.heap.statement_context:
                                            value_1709 = local_t2p_l3837_a4ca136f03_1700
                                            value_1710 = _Cell(value_1709)
                                            _stmt_stack[-1].append(value_1710)
                                            value_1711 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1711)
                                            value_1712 = _Cell("debug")
                                            _stmt_stack[-1].append(value_1712)
                                            value_1713 = _Cell(0.0)
                                            _stmt_stack[-1].append(value_1713)
                                            value_1714 = _Cell("()=>this.options.debug")
                                            _stmt_stack[-1].append(value_1714)
                                            value_1715 = _Cell(False)
                                            _stmt_stack[-1].append(value_1715)
                                            value_1716 = _Cell(True)
                                            _stmt_stack[-1].append(value_1716)
                                            value_1717 = local_t2p_l3662_61f7a59b07_0.get()
                                            _stmt_stack[-1].append(value_1717)
                                            value_1718 = _Cell(value_1717)
                                            _stmt_stack[-1].append(value_1718)
                                            value_1719 = local_t2p_l3674_1a2dc82137_12.get()
                                            _stmt_stack[-1].append(value_1719)
                                            value_1720 = _Cell(value_1719)
                                            _stmt_stack[-1].append(value_1720)
                                            def value_1721(capture0, capture1):
                                                def invoke(argument2, argument3, argument4, argument5):
                                                    return unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                def clone():
                                                    value_1722 = capture0.get()
                                                    value_1723 = _Cell(value_1722)
                                                    value_1724 = capture1.get()
                                                    value_1725 = _storage._copy_e18b50ad06c684(value_1724, True)
                                                    value_1726 = _Cell(value_1725)
                                                    return value_1721(value_1723, value_1726)
                                                return _Function(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024, invoke, clone, state._function_code(unit_4029e073410b.fn_chunk_react_virtual_mjs_t2p_call_23254___a360251024), (state, capture0, capture1,))
                                            value_1727 = _roots.keep(value_1721(value_1718, value_1720))
                                            value_1728 = _Cell(value_1727)
                                            _stmt_stack[-1].append(value_1728)
                                            value_1729 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1712, value_1713, value_1714, value_1715, value_1716, value_1728)
                                            _stmt_stack[-1].append(value_1729)
                                            value_1730 = _Cell(value_1729)
                                            _stmt_stack[-1].append(value_1730)
                                            value_1731 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1710, value_1711, value_1730)
                                        value_1732 = local_t2p_l3837_a4ca136f03_1700
                                        value_1733 = value_1732
                                    value_1734 = _Cell(value_1733)
                                    _stmt_stack[-1].append(value_1734)
                                    value_1735 = _roots.keep(_Vector([value_1685, value_1699, value_1734], 3))
                                    local_t2p_l3838_65d1a4a85a_1735 = _roots.bind(_Cell(value_1735))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1737 = _roots.keep(local_t2p_l3838_65d1a4a85a_1735)
                                value_1738 = value_1737
                            value_1739 = _Cell(value_1738)
                            _stmt_stack[-1].append(value_1739)
                            value_1740 = _Cell("memo")
                            _stmt_stack[-1].append(value_1740)
                            value_1741 = _Cell(True)
                            _stmt_stack[-1].append(value_1741)
                            value_1742 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1664, value_1666, value_1739, value_1740, value_1741)
                            _stmt_stack[-1].append(value_1742)
                            local_t2p_l3839_b13d9719b8_1742 = value_1742
                            _roots.scopes[-1].append(local_t2p_l3839_b13d9719b8_1742)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1744 = local_t2p_l3835_f0ac87b23f_1656
                            value_1745 = _Cell(value_1744)
                            _stmt_stack[-1].append(value_1745)
                            value_1746 = local_t2p_l3836_7d9bdd5550_1659
                            value_1747 = _Cell(value_1746)
                            _stmt_stack[-1].append(value_1747)
                            value_1748 = local_t2p_l3839_b13d9719b8_1742
                            value_1749 = _Cell(value_1748)
                            _stmt_stack[-1].append(value_1749)
                            value_1750 = _Cell(True)
                            _stmt_stack[-1].append(value_1750)
                            value_1751 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1745, value_1747, value_1749, value_1750)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1752 = local_t2p_l3839_b13d9719b8_1742
                        value_1753 = value_1752
                    value_1754 = _roots.keep(value_1753)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1755 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3840_a6c43235c6_1755 = value_1755
                        _roots.scopes[-1].append(local_t2p_l3840_a6c43235c6_1755)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1757 = "getVirtualItemForOffset"
                        value_1758 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1757,))
                        local_t2p_l3841_36d9ac32e6_1758 = value_1758
                        _roots.scopes[-1].append(local_t2p_l3841_36d9ac32e6_1758)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1760 = _Cell("")
                            _stmt_stack[-1].append(value_1760)
                            value_1761 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1761)
                            value_1762 = _Cell("offset=>{const measurements=this.getMeasurements();if(measurements.length===0)return;const flat=this._flatMeasurements;const useFlat=this.options.lanes===1&&flat!=null;return notUndefined(measurements[findNearestBinarySearch(0,measurements.length-1,useFlat?i=>flat[i*2]:i=>notUndefined(measurements[i]).start,offset)])}")
                            _stmt_stack[-1].append(value_1762)
                            value_1763 = _Cell(False)
                            _stmt_stack[-1].append(value_1763)
                            value_1764 = _Cell(True)
                            _stmt_stack[-1].append(value_1764)
                            value_1765 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1765)
                            value_1766 = _Cell(value_1765)
                            _stmt_stack[-1].append(value_1766)
                            value_1767 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1767)
                            value_1768 = _Cell(value_1767)
                            _stmt_stack[-1].append(value_1768)
                            value_1769 = local_t2p_l3665_f8ee80272b_3.get()
                            _stmt_stack[-1].append(value_1769)
                            value_1770 = _Cell(value_1769)
                            _stmt_stack[-1].append(value_1770)
                            value_1771 = local_t2p_l3672_feb43a1c7b_10.get()
                            _stmt_stack[-1].append(value_1771)
                            value_1772 = _Cell(value_1771)
                            _stmt_stack[-1].append(value_1772)
                            def value_1773(capture0, capture1, capture2, capture3):
                                def invoke(argument4, argument5, argument6, argument7):
                                    return fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e(state, capture0, capture1, capture2, capture3, _Cell(argument4), _Cell(argument5), _Cell(argument6), _Cell(argument7))
                                def clone():
                                    value_1774 = capture0.get()
                                    value_1775 = _Cell(value_1774)
                                    value_1776 = capture1.get()
                                    value_1777 = _storage._copy_e18b50ad06c684(value_1776, True)
                                    value_1778 = _Cell(value_1777)
                                    value_1779 = capture2.get()
                                    value_1780 = _Cell(value_1779)
                                    value_1781 = capture3.get()
                                    value_1782 = _Cell(value_1781)
                                    return value_1773(value_1775, value_1778, value_1780, value_1782)
                                return _Function(fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e, invoke, clone, state._function_code(fn_chunk_react_virtual_mjs_t2p_call_23308___1e0c1f4d8e), (state, capture0, capture1, capture2, capture3,))
                            value_1783 = _roots.keep(value_1773(value_1766, value_1768, value_1770, value_1772))
                            value_1784 = _Cell(value_1783)
                            _stmt_stack[-1].append(value_1784)
                            value_1785 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1760, value_1761, value_1762, value_1763, value_1764, value_1784)
                            _stmt_stack[-1].append(value_1785)
                            local_t2p_l3842_f330ca5038_1785 = value_1785
                            _roots.scopes[-1].append(local_t2p_l3842_f330ca5038_1785)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1787 = local_t2p_l3840_a6c43235c6_1755
                            value_1788 = _Cell(value_1787)
                            _stmt_stack[-1].append(value_1788)
                            value_1789 = local_t2p_l3841_36d9ac32e6_1758
                            value_1790 = _Cell(value_1789)
                            _stmt_stack[-1].append(value_1790)
                            value_1791 = local_t2p_l3842_f330ca5038_1785
                            value_1792 = _Cell(value_1791)
                            _stmt_stack[-1].append(value_1792)
                            value_1793 = _Cell(True)
                            _stmt_stack[-1].append(value_1793)
                            value_1794 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1788, value_1790, value_1792, value_1793)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1795 = local_t2p_l3842_f330ca5038_1785
                        value_1796 = value_1795
                    value_1797 = _roots.keep(value_1796)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1798 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3843_43470a6081_1798 = value_1798
                        _roots.scopes[-1].append(local_t2p_l3843_43470a6081_1798)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1800 = "getMaxScrollOffset"
                        value_1801 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1800,))
                        local_t2p_l3844_202d9632a3_1801 = value_1801
                        _roots.scopes[-1].append(local_t2p_l3844_202d9632a3_1801)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1803 = _Cell("")
                            _stmt_stack[-1].append(value_1803)
                            value_1804 = _Cell(0.0)
                            _stmt_stack[-1].append(value_1804)
                            value_1805 = _Cell("()=>{if(!this.scrollElement)return 0;if(`scrollHeight`in this.scrollElement)return this.options.horizontal?this.scrollElement.scrollWidth-this.scrollElement.clientWidth:this.scrollElement.scrollHeight-this.scrollElement.clientHeight;else{const doc=this.scrollElement.document.documentElement;return this.options.horizontal?doc.scrollWidth-this.scrollElement.innerWidth:doc.scrollHeight-this.scrollElement.innerHeight}}")
                            _stmt_stack[-1].append(value_1805)
                            value_1806 = _Cell(False)
                            _stmt_stack[-1].append(value_1806)
                            value_1807 = _Cell(True)
                            _stmt_stack[-1].append(value_1807)
                            value_1808 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1808)
                            value_1809 = _Cell(value_1808)
                            _stmt_stack[-1].append(value_1809)
                            value_1810 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1810)
                            value_1811 = _Cell(value_1810)
                            _stmt_stack[-1].append(value_1811)
                            def value_1812(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1813 = capture0.get()
                                    value_1814 = _Cell(value_1813)
                                    value_1815 = capture1.get()
                                    value_1816 = _storage._copy_e18b50ad06c684(value_1815, True)
                                    value_1817 = _Cell(value_1816)
                                    return value_1812(value_1814, value_1817)
                                return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_23652___ac2c916642), (state, capture0, capture1,))
                            value_1818 = _roots.keep(value_1812(value_1809, value_1811))
                            value_1819 = _Cell(value_1818)
                            _stmt_stack[-1].append(value_1819)
                            value_1820 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1803, value_1804, value_1805, value_1806, value_1807, value_1819)
                            _stmt_stack[-1].append(value_1820)
                            local_t2p_l3845_213399563f_1820 = value_1820
                            _roots.scopes[-1].append(local_t2p_l3845_213399563f_1820)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1822 = local_t2p_l3843_43470a6081_1798
                            value_1823 = _Cell(value_1822)
                            _stmt_stack[-1].append(value_1823)
                            value_1824 = local_t2p_l3844_202d9632a3_1801
                            value_1825 = _Cell(value_1824)
                            _stmt_stack[-1].append(value_1825)
                            value_1826 = local_t2p_l3845_213399563f_1820
                            value_1827 = _Cell(value_1826)
                            _stmt_stack[-1].append(value_1827)
                            value_1828 = _Cell(True)
                            _stmt_stack[-1].append(value_1828)
                            value_1829 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1823, value_1825, value_1827, value_1828)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1830 = local_t2p_l3845_213399563f_1820
                        value_1831 = value_1830
                    value_1832 = _roots.keep(value_1831)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1833 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3846_7a872309e4_1833 = value_1833
                        _roots.scopes[-1].append(local_t2p_l3846_7a872309e4_1833)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1835 = "getVirtualDistanceFromEnd"
                        value_1836 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1835,))
                        local_t2p_l3847_641b28ce8b_1836 = value_1836
                        _roots.scopes[-1].append(local_t2p_l3847_641b28ce8b_1836)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1838 = _Cell("")
                            _stmt_stack[-1].append(value_1838)
                            value_1839 = _Cell(0.0)
                            _stmt_stack[-1].append(value_1839)
                            value_1840 = _Cell("()=>{return Math.max(this.getTotalSize()-this.getSize()-this.getScrollOffset(),0)}")
                            _stmt_stack[-1].append(value_1840)
                            value_1841 = _Cell(False)
                            _stmt_stack[-1].append(value_1841)
                            value_1842 = _Cell(True)
                            _stmt_stack[-1].append(value_1842)
                            value_1843 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1843)
                            value_1844 = _Cell(value_1843)
                            _stmt_stack[-1].append(value_1844)
                            value_1845 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1845)
                            value_1846 = _Cell(value_1845)
                            _stmt_stack[-1].append(value_1846)
                            def value_1847(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1848 = capture0.get()
                                    value_1849 = _Cell(value_1848)
                                    value_1850 = capture1.get()
                                    value_1851 = _storage._copy_e18b50ad06c684(value_1850, True)
                                    value_1852 = _Cell(value_1851)
                                    return value_1847(value_1849, value_1852)
                                return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_24102___029d2cbe61), (state, capture0, capture1,))
                            value_1853 = _roots.keep(value_1847(value_1844, value_1846))
                            value_1854 = _Cell(value_1853)
                            _stmt_stack[-1].append(value_1854)
                            value_1855 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1838, value_1839, value_1840, value_1841, value_1842, value_1854)
                            _stmt_stack[-1].append(value_1855)
                            local_t2p_l3848_003e90cef7_1855 = value_1855
                            _roots.scopes[-1].append(local_t2p_l3848_003e90cef7_1855)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1857 = local_t2p_l3846_7a872309e4_1833
                            value_1858 = _Cell(value_1857)
                            _stmt_stack[-1].append(value_1858)
                            value_1859 = local_t2p_l3847_641b28ce8b_1836
                            value_1860 = _Cell(value_1859)
                            _stmt_stack[-1].append(value_1860)
                            value_1861 = local_t2p_l3848_003e90cef7_1855
                            value_1862 = _Cell(value_1861)
                            _stmt_stack[-1].append(value_1862)
                            value_1863 = _Cell(True)
                            _stmt_stack[-1].append(value_1863)
                            value_1864 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1858, value_1860, value_1862, value_1863)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1865 = local_t2p_l3848_003e90cef7_1855
                        value_1866 = value_1865
                    value_1867 = _roots.keep(value_1866)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1868 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3849_6c519710f3_1868 = value_1868
                        _roots.scopes[-1].append(local_t2p_l3849_6c519710f3_1868)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1870 = "getDistanceFromEnd"
                        value_1871 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1870,))
                        local_t2p_l3850_aa3d3e0563_1871 = value_1871
                        _roots.scopes[-1].append(local_t2p_l3850_aa3d3e0563_1871)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1873 = _Cell("")
                            _stmt_stack[-1].append(value_1873)
                            value_1874 = _Cell(0.0)
                            _stmt_stack[-1].append(value_1874)
                            value_1875 = _Cell("()=>{return Math.max(this.getMaxScrollOffset()-this.getScrollOffset(),0)}")
                            _stmt_stack[-1].append(value_1875)
                            value_1876 = _Cell(False)
                            _stmt_stack[-1].append(value_1876)
                            value_1877 = _Cell(True)
                            _stmt_stack[-1].append(value_1877)
                            value_1878 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1878)
                            value_1879 = _Cell(value_1878)
                            _stmt_stack[-1].append(value_1879)
                            value_1880 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1880)
                            value_1881 = _Cell(value_1880)
                            _stmt_stack[-1].append(value_1881)
                            def value_1882(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1883 = capture0.get()
                                    value_1884 = _Cell(value_1883)
                                    value_1885 = capture1.get()
                                    value_1886 = _storage._copy_e18b50ad06c684(value_1885, True)
                                    value_1887 = _Cell(value_1886)
                                    return value_1882(value_1884, value_1887)
                                return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24209___2a0415480d), (state, capture0, capture1,))
                            value_1888 = _roots.keep(value_1882(value_1879, value_1881))
                            value_1889 = _Cell(value_1888)
                            _stmt_stack[-1].append(value_1889)
                            value_1890 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1873, value_1874, value_1875, value_1876, value_1877, value_1889)
                            _stmt_stack[-1].append(value_1890)
                            local_t2p_l3851_455b25c2f8_1890 = value_1890
                            _roots.scopes[-1].append(local_t2p_l3851_455b25c2f8_1890)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1892 = local_t2p_l3849_6c519710f3_1868
                            value_1893 = _Cell(value_1892)
                            _stmt_stack[-1].append(value_1893)
                            value_1894 = local_t2p_l3850_aa3d3e0563_1871
                            value_1895 = _Cell(value_1894)
                            _stmt_stack[-1].append(value_1895)
                            value_1896 = local_t2p_l3851_455b25c2f8_1890
                            value_1897 = _Cell(value_1896)
                            _stmt_stack[-1].append(value_1897)
                            value_1898 = _Cell(True)
                            _stmt_stack[-1].append(value_1898)
                            value_1899 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1893, value_1895, value_1897, value_1898)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1900 = local_t2p_l3851_455b25c2f8_1890
                        value_1901 = value_1900
                    value_1902 = _roots.keep(value_1901)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1903 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3852_b82dc57332_1903 = value_1903
                        _roots.scopes[-1].append(local_t2p_l3852_b82dc57332_1903)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1905 = "isAtEnd"
                        value_1906 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1905,))
                        local_t2p_l3853_5291c51fc2_1906 = value_1906
                        _roots.scopes[-1].append(local_t2p_l3853_5291c51fc2_1906)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1908 = _Cell("")
                            _stmt_stack[-1].append(value_1908)
                            value_1909 = _Cell(0.0)
                            _stmt_stack[-1].append(value_1909)
                            value_1910 = _Cell("(threshold=this.options.scrollEndThreshold)=>{return this.getDistanceFromEnd()<=threshold}")
                            _stmt_stack[-1].append(value_1910)
                            value_1911 = _Cell(False)
                            _stmt_stack[-1].append(value_1911)
                            value_1912 = _Cell(True)
                            _stmt_stack[-1].append(value_1912)
                            value_1913 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1913)
                            value_1914 = _Cell(value_1913)
                            _stmt_stack[-1].append(value_1914)
                            value_1915 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1915)
                            value_1916 = _Cell(value_1915)
                            _stmt_stack[-1].append(value_1916)
                            def value_1917(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1918 = capture0.get()
                                    value_1919 = _Cell(value_1918)
                                    value_1920 = capture1.get()
                                    value_1921 = _storage._copy_e18b50ad06c684(value_1920, True)
                                    value_1922 = _Cell(value_1921)
                                    return value_1917(value_1919, value_1922)
                                return _Function(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f, invoke, clone, state._function_code(unit_e4a160effbf3.fn_chunk_react_virtual_mjs_t2p_call_24296___40324b164f), (state, capture0, capture1,))
                            value_1923 = _roots.keep(value_1917(value_1914, value_1916))
                            value_1924 = _Cell(value_1923)
                            _stmt_stack[-1].append(value_1924)
                            value_1925 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1908, value_1909, value_1910, value_1911, value_1912, value_1924)
                            _stmt_stack[-1].append(value_1925)
                            local_t2p_l3854_210158c21c_1925 = value_1925
                            _roots.scopes[-1].append(local_t2p_l3854_210158c21c_1925)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1927 = local_t2p_l3852_b82dc57332_1903
                            value_1928 = _Cell(value_1927)
                            _stmt_stack[-1].append(value_1928)
                            value_1929 = local_t2p_l3853_5291c51fc2_1906
                            value_1930 = _Cell(value_1929)
                            _stmt_stack[-1].append(value_1930)
                            value_1931 = local_t2p_l3854_210158c21c_1925
                            value_1932 = _Cell(value_1931)
                            _stmt_stack[-1].append(value_1932)
                            value_1933 = _Cell(True)
                            _stmt_stack[-1].append(value_1933)
                            value_1934 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1928, value_1930, value_1932, value_1933)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1935 = local_t2p_l3854_210158c21c_1925
                        value_1936 = value_1935
                    value_1937 = _roots.keep(value_1936)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1938 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3855_1a51f03080_1938 = value_1938
                        _roots.scopes[-1].append(local_t2p_l3855_1a51f03080_1938)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1940 = "getOffsetForAlignment"
                        value_1941 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1940,))
                        local_t2p_l3856_d61eed37bc_1941 = value_1941
                        _roots.scopes[-1].append(local_t2p_l3856_d61eed37bc_1941)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1943 = _Cell("")
                            _stmt_stack[-1].append(value_1943)
                            value_1944 = _Cell(2.0)
                            _stmt_stack[-1].append(value_1944)
                            value_1945 = _Cell("(toOffset,align,itemSize=0)=>{if(!this.scrollElement)return 0;const size=this.getSize();const scrollOffset=this.getScrollOffset();if(align===`auto`)align=toOffset>=scrollOffset+size?`end`:`start`;if(align===`center`)toOffset+=(itemSize-size)/2;else if(align===`end`)toOffset-=size;const maxOffset=this.getMaxScrollOffset();return Math.max(Math.min(maxOffset,toOffset),0)}")
                            _stmt_stack[-1].append(value_1945)
                            value_1946 = _Cell(False)
                            _stmt_stack[-1].append(value_1946)
                            value_1947 = _Cell(True)
                            _stmt_stack[-1].append(value_1947)
                            value_1948 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1948)
                            value_1949 = _Cell(value_1948)
                            _stmt_stack[-1].append(value_1949)
                            value_1950 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1950)
                            value_1951 = _Cell(value_1950)
                            _stmt_stack[-1].append(value_1951)
                            def value_1952(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1953 = capture0.get()
                                    value_1954 = _Cell(value_1953)
                                    value_1955 = capture1.get()
                                    value_1956 = _storage._copy_e18b50ad06c684(value_1955, True)
                                    value_1957 = _Cell(value_1956)
                                    return value_1952(value_1954, value_1957)
                                return _Function(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e, invoke, clone, state._function_code(unit_4e31027b0653.fn_chunk_react_virtual_mjs_t2p_call_24414___1d03ada37e), (state, capture0, capture1,))
                            value_1958 = _roots.keep(value_1952(value_1949, value_1951))
                            value_1959 = _Cell(value_1958)
                            _stmt_stack[-1].append(value_1959)
                            value_1960 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1943, value_1944, value_1945, value_1946, value_1947, value_1959)
                            _stmt_stack[-1].append(value_1960)
                            local_t2p_l3857_cee0c1278d_1960 = value_1960
                            _roots.scopes[-1].append(local_t2p_l3857_cee0c1278d_1960)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1962 = local_t2p_l3855_1a51f03080_1938
                            value_1963 = _Cell(value_1962)
                            _stmt_stack[-1].append(value_1963)
                            value_1964 = local_t2p_l3856_d61eed37bc_1941
                            value_1965 = _Cell(value_1964)
                            _stmt_stack[-1].append(value_1965)
                            value_1966 = local_t2p_l3857_cee0c1278d_1960
                            value_1967 = _Cell(value_1966)
                            _stmt_stack[-1].append(value_1967)
                            value_1968 = _Cell(True)
                            _stmt_stack[-1].append(value_1968)
                            value_1969 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1963, value_1965, value_1967, value_1968)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1970 = local_t2p_l3857_cee0c1278d_1960
                        value_1971 = value_1970
                    value_1972 = _roots.keep(value_1971)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_1973 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3858_0abf269fd6_1973 = value_1973
                        _roots.scopes[-1].append(local_t2p_l3858_0abf269fd6_1973)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_1975 = "getOffsetForIndex"
                        value_1976 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1975,))
                        local_t2p_l3859_f6d8d74848_1976 = value_1976
                        _roots.scopes[-1].append(local_t2p_l3859_f6d8d74848_1976)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_1978 = _Cell("")
                            _stmt_stack[-1].append(value_1978)
                            value_1979 = _Cell(1.0)
                            _stmt_stack[-1].append(value_1979)
                            value_1980 = _Cell("(index,align=`auto`)=>{index=Math.max(0,Math.min(index,this.options.count-1));const size=this.getSize();const scrollOffset=this.getScrollOffset();const item=this.measurementsCache[index];if(!item)return;if(align===`auto`)if(item.end>=scrollOffset+size-this.options.scrollPaddingEnd)align=`end`;else if(item.start<=scrollOffset+this.options.scrollPaddingStart)align=`start`;else return[scrollOffset,align];if(align===`end`&&index===this.options.count-1)return[this.getMaxScrollOffset(),align];const toOffset=align===`end`?item.end+this.options.scrollPaddingEnd:item.start-this.options.scrollPaddingStart;return[this.getOffsetForAlignment(toOffset,align,item.size),align]}")
                            _stmt_stack[-1].append(value_1980)
                            value_1981 = _Cell(False)
                            _stmt_stack[-1].append(value_1981)
                            value_1982 = _Cell(True)
                            _stmt_stack[-1].append(value_1982)
                            value_1983 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_1983)
                            value_1984 = _Cell(value_1983)
                            _stmt_stack[-1].append(value_1984)
                            value_1985 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_1985)
                            value_1986 = _Cell(value_1985)
                            _stmt_stack[-1].append(value_1986)
                            def value_1987(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_1988 = capture0.get()
                                    value_1989 = _Cell(value_1988)
                                    value_1990 = capture1.get()
                                    value_1991 = _storage._copy_e18b50ad06c684(value_1990, True)
                                    value_1992 = _Cell(value_1991)
                                    return value_1987(value_1989, value_1992)
                                return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_24809___3ddc11ff13), (state, capture0, capture1,))
                            value_1993 = _roots.keep(value_1987(value_1984, value_1986))
                            value_1994 = _Cell(value_1993)
                            _stmt_stack[-1].append(value_1994)
                            value_1995 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1978, value_1979, value_1980, value_1981, value_1982, value_1994)
                            _stmt_stack[-1].append(value_1995)
                            local_t2p_l3860_fa04b1060c_1995 = value_1995
                            _roots.scopes[-1].append(local_t2p_l3860_fa04b1060c_1995)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_1997 = local_t2p_l3858_0abf269fd6_1973
                            value_1998 = _Cell(value_1997)
                            _stmt_stack[-1].append(value_1998)
                            value_1999 = local_t2p_l3859_f6d8d74848_1976
                            value_2000 = _Cell(value_1999)
                            _stmt_stack[-1].append(value_2000)
                            value_2001 = local_t2p_l3860_fa04b1060c_1995
                            value_2002 = _Cell(value_2001)
                            _stmt_stack[-1].append(value_2002)
                            value_2003 = _Cell(True)
                            _stmt_stack[-1].append(value_2003)
                            value_2004 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_1998, value_2000, value_2002, value_2003)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2005 = local_t2p_l3860_fa04b1060c_1995
                        value_2006 = value_2005
                    value_2007 = _roots.keep(value_2006)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2008 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3861_92adf6d81c_2008 = value_2008
                        _roots.scopes[-1].append(local_t2p_l3861_92adf6d81c_2008)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2010 = "scrollToOffset"
                        value_2011 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2010,))
                        local_t2p_l3862_a481ae4b29_2011 = value_2011
                        _roots.scopes[-1].append(local_t2p_l3862_a481ae4b29_2011)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2013 = _Cell("")
                            _stmt_stack[-1].append(value_2013)
                            value_2014 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2014)
                            value_2015 = _Cell("(toOffset,{align=`start`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;const offset=this.getOffsetForAlignment(toOffset,align);const now=this.now();this.scrollState={index:null,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()}")
                            _stmt_stack[-1].append(value_2015)
                            value_2016 = _Cell(False)
                            _stmt_stack[-1].append(value_2016)
                            value_2017 = _Cell(True)
                            _stmt_stack[-1].append(value_2017)
                            value_2018 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2018)
                            value_2019 = _Cell(value_2018)
                            _stmt_stack[-1].append(value_2019)
                            value_2020 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2020)
                            value_2021 = _Cell(value_2020)
                            _stmt_stack[-1].append(value_2021)
                            def value_2022(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2023 = capture0.get()
                                    value_2024 = _Cell(value_2023)
                                    value_2025 = capture1.get()
                                    value_2026 = _storage._copy_e18b50ad06c684(value_2025, True)
                                    value_2027 = _Cell(value_2026)
                                    return value_2022(value_2024, value_2027)
                                return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_25500___05e958af2f), (state, capture0, capture1,))
                            value_2028 = _roots.keep(value_2022(value_2019, value_2021))
                            value_2029 = _Cell(value_2028)
                            _stmt_stack[-1].append(value_2029)
                            value_2030 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2013, value_2014, value_2015, value_2016, value_2017, value_2029)
                            _stmt_stack[-1].append(value_2030)
                            local_t2p_l3863_7ccb64ff63_2030 = value_2030
                            _roots.scopes[-1].append(local_t2p_l3863_7ccb64ff63_2030)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2032 = local_t2p_l3861_92adf6d81c_2008
                            value_2033 = _Cell(value_2032)
                            _stmt_stack[-1].append(value_2033)
                            value_2034 = local_t2p_l3862_a481ae4b29_2011
                            value_2035 = _Cell(value_2034)
                            _stmt_stack[-1].append(value_2035)
                            value_2036 = local_t2p_l3863_7ccb64ff63_2030
                            value_2037 = _Cell(value_2036)
                            _stmt_stack[-1].append(value_2037)
                            value_2038 = _Cell(True)
                            _stmt_stack[-1].append(value_2038)
                            value_2039 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2033, value_2035, value_2037, value_2038)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2040 = local_t2p_l3863_7ccb64ff63_2030
                        value_2041 = value_2040
                    value_2042 = _roots.keep(value_2041)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2043 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3864_a42751628a_2043 = value_2043
                        _roots.scopes[-1].append(local_t2p_l3864_a42751628a_2043)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2045 = "scrollToIndex"
                        value_2046 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2045,))
                        local_t2p_l3865_e200b06c18_2046 = value_2046
                        _roots.scopes[-1].append(local_t2p_l3865_e200b06c18_2046)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2048 = _Cell("")
                            _stmt_stack[-1].append(value_2048)
                            value_2049 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2049)
                            value_2050 = _Cell("(index,{align:initialAlign=`auto`,behavior=`auto`}={})=>{this._iosDeferredAdjustment=0;index=Math.max(0,Math.min(index,this.options.count-1));const offsetInfo=this.getOffsetForIndex(index,initialAlign);if(!offsetInfo)return;const[offset,align]=offsetInfo;const now=this.now();this.scrollState={index,align,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()}")
                            _stmt_stack[-1].append(value_2050)
                            value_2051 = _Cell(False)
                            _stmt_stack[-1].append(value_2051)
                            value_2052 = _Cell(True)
                            _stmt_stack[-1].append(value_2052)
                            value_2053 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2053)
                            value_2054 = _Cell(value_2053)
                            _stmt_stack[-1].append(value_2054)
                            value_2055 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2055)
                            value_2056 = _Cell(value_2055)
                            _stmt_stack[-1].append(value_2056)
                            def value_2057(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2058 = capture0.get()
                                    value_2059 = _Cell(value_2058)
                                    value_2060 = capture1.get()
                                    value_2061 = _storage._copy_e18b50ad06c684(value_2060, True)
                                    value_2062 = _Cell(value_2061)
                                    return value_2057(value_2059, value_2062)
                                return _Function(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105, invoke, clone, state._function_code(unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_call_25863___b4a8fca105), (state, capture0, capture1,))
                            value_2063 = _roots.keep(value_2057(value_2054, value_2056))
                            value_2064 = _Cell(value_2063)
                            _stmt_stack[-1].append(value_2064)
                            value_2065 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2048, value_2049, value_2050, value_2051, value_2052, value_2064)
                            _stmt_stack[-1].append(value_2065)
                            local_t2p_l3866_5ccf54ee2d_2065 = value_2065
                            _roots.scopes[-1].append(local_t2p_l3866_5ccf54ee2d_2065)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2067 = local_t2p_l3864_a42751628a_2043
                            value_2068 = _Cell(value_2067)
                            _stmt_stack[-1].append(value_2068)
                            value_2069 = local_t2p_l3865_e200b06c18_2046
                            value_2070 = _Cell(value_2069)
                            _stmt_stack[-1].append(value_2070)
                            value_2071 = local_t2p_l3866_5ccf54ee2d_2065
                            value_2072 = _Cell(value_2071)
                            _stmt_stack[-1].append(value_2072)
                            value_2073 = _Cell(True)
                            _stmt_stack[-1].append(value_2073)
                            value_2074 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2068, value_2070, value_2072, value_2073)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2075 = local_t2p_l3866_5ccf54ee2d_2065
                        value_2076 = value_2075
                    value_2077 = _roots.keep(value_2076)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2078 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3867_e7565cc0e4_2078 = value_2078
                        _roots.scopes[-1].append(local_t2p_l3867_e7565cc0e4_2078)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2080 = "scrollBy"
                        value_2081 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2080,))
                        local_t2p_l3868_c5379fbb25_2081 = value_2081
                        _roots.scopes[-1].append(local_t2p_l3868_c5379fbb25_2081)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2083 = _Cell("")
                            _stmt_stack[-1].append(value_2083)
                            value_2084 = _Cell(1.0)
                            _stmt_stack[-1].append(value_2084)
                            value_2085 = _Cell("(delta,{behavior=`auto`}={})=>{const offset=this.getScrollOffset()+delta;const now=this.now();this.scrollState={index:null,align:`start`,behavior,startedAt:now,lastTargetOffset:offset,stableFrames:0};this._scrollToOffset(offset,{adjustments:void 0,behavior});this.scheduleScrollReconcile()}")
                            _stmt_stack[-1].append(value_2085)
                            value_2086 = _Cell(False)
                            _stmt_stack[-1].append(value_2086)
                            value_2087 = _Cell(True)
                            _stmt_stack[-1].append(value_2087)
                            value_2088 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2088)
                            value_2089 = _Cell(value_2088)
                            _stmt_stack[-1].append(value_2089)
                            value_2090 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2090)
                            value_2091 = _Cell(value_2090)
                            _stmt_stack[-1].append(value_2091)
                            def value_2092(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2093 = capture0.get()
                                    value_2094 = _Cell(value_2093)
                                    value_2095 = capture1.get()
                                    value_2096 = _storage._copy_e18b50ad06c684(value_2095, True)
                                    value_2097 = _Cell(value_2096)
                                    return value_2092(value_2094, value_2097)
                                return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26337___e35369fd94), (state, capture0, capture1,))
                            value_2098 = _roots.keep(value_2092(value_2089, value_2091))
                            value_2099 = _Cell(value_2098)
                            _stmt_stack[-1].append(value_2099)
                            value_2100 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2083, value_2084, value_2085, value_2086, value_2087, value_2099)
                            _stmt_stack[-1].append(value_2100)
                            local_t2p_l3869_0722a4e760_2100 = value_2100
                            _roots.scopes[-1].append(local_t2p_l3869_0722a4e760_2100)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2102 = local_t2p_l3867_e7565cc0e4_2078
                            value_2103 = _Cell(value_2102)
                            _stmt_stack[-1].append(value_2103)
                            value_2104 = local_t2p_l3868_c5379fbb25_2081
                            value_2105 = _Cell(value_2104)
                            _stmt_stack[-1].append(value_2105)
                            value_2106 = local_t2p_l3869_0722a4e760_2100
                            value_2107 = _Cell(value_2106)
                            _stmt_stack[-1].append(value_2107)
                            value_2108 = _Cell(True)
                            _stmt_stack[-1].append(value_2108)
                            value_2109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2103, value_2105, value_2107, value_2108)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2110 = local_t2p_l3869_0722a4e760_2100
                        value_2111 = value_2110
                    value_2112 = _roots.keep(value_2111)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2113 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3870_f0ca896722_2113 = value_2113
                        _roots.scopes[-1].append(local_t2p_l3870_f0ca896722_2113)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2115 = "scrollToEnd"
                        value_2116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2115,))
                        local_t2p_l3871_512b1a6e06_2116 = value_2116
                        _roots.scopes[-1].append(local_t2p_l3871_512b1a6e06_2116)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2118 = _Cell("")
                            _stmt_stack[-1].append(value_2118)
                            value_2119 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2119)
                            value_2120 = _Cell("({behavior=`auto`}={})=>{if(this.options.count>0){this.scrollToIndex(this.options.count-1,{align:`end`,behavior});return}this.scrollToOffset(Math.max(this.getTotalSize()-this.getSize(),0),{behavior})}")
                            _stmt_stack[-1].append(value_2120)
                            value_2121 = _Cell(False)
                            _stmt_stack[-1].append(value_2121)
                            value_2122 = _Cell(True)
                            _stmt_stack[-1].append(value_2122)
                            value_2123 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2123)
                            value_2124 = _Cell(value_2123)
                            _stmt_stack[-1].append(value_2124)
                            value_2125 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2125)
                            value_2126 = _Cell(value_2125)
                            _stmt_stack[-1].append(value_2126)
                            def value_2127(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2128 = capture0.get()
                                    value_2129 = _Cell(value_2128)
                                    value_2130 = capture1.get()
                                    value_2131 = _storage._copy_e18b50ad06c684(value_2130, True)
                                    value_2132 = _Cell(value_2131)
                                    return value_2127(value_2129, value_2132)
                                return _Function(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77, invoke, clone, state._function_code(unit_010ddc700f9b.fn_chunk_react_virtual_mjs_t2p_call_26645___8c6c570c77), (state, capture0, capture1,))
                            value_2133 = _roots.keep(value_2127(value_2124, value_2126))
                            value_2134 = _Cell(value_2133)
                            _stmt_stack[-1].append(value_2134)
                            value_2135 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2118, value_2119, value_2120, value_2121, value_2122, value_2134)
                            _stmt_stack[-1].append(value_2135)
                            local_t2p_l3872_e74b92c07b_2135 = value_2135
                            _roots.scopes[-1].append(local_t2p_l3872_e74b92c07b_2135)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2137 = local_t2p_l3870_f0ca896722_2113
                            value_2138 = _Cell(value_2137)
                            _stmt_stack[-1].append(value_2138)
                            value_2139 = local_t2p_l3871_512b1a6e06_2116
                            value_2140 = _Cell(value_2139)
                            _stmt_stack[-1].append(value_2140)
                            value_2141 = local_t2p_l3872_e74b92c07b_2135
                            value_2142 = _Cell(value_2141)
                            _stmt_stack[-1].append(value_2142)
                            value_2143 = _Cell(True)
                            _stmt_stack[-1].append(value_2143)
                            value_2144 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2138, value_2140, value_2142, value_2143)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2145 = local_t2p_l3872_e74b92c07b_2135
                        value_2146 = value_2145
                    value_2147 = _roots.keep(value_2146)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2148 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3873_eddbc3eac8_2148 = value_2148
                        _roots.scopes[-1].append(local_t2p_l3873_eddbc3eac8_2148)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2150 = "getTotalSize"
                        value_2151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2150,))
                        local_t2p_l3874_b49b831bde_2151 = value_2151
                        _roots.scopes[-1].append(local_t2p_l3874_b49b831bde_2151)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2153 = _Cell("")
                            _stmt_stack[-1].append(value_2153)
                            value_2154 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2154)
                            value_2155 = _Cell("()=>{var _a;const measurements=this.getMeasurements();let end;if(measurements.length===0)end=this.options.paddingStart;else if(this.options.lanes===1){const lastIdx=measurements.length-1;const flat=this._flatMeasurements;if(flat!=null)end=flat[lastIdx*2]+flat[lastIdx*2+1];else end=((_a=measurements[lastIdx])==null?void 0:_a.end)??0}else{const endByLane=Array(this.options.lanes).fill(null);let endIndex=measurements.length-1;while(endIndex>=0&&endByLane.some(val=>val===null)){const item=measurements[endIndex];if(endByLane[item.lane]===null)endByLane[item.lane]=item.end;endIndex--}end=Math.max(...endByLane.filter(val=>val!==null))}return Math.max(end-this.options.scrollMargin+this.options.paddingEnd,0)}")
                            _stmt_stack[-1].append(value_2155)
                            value_2156 = _Cell(False)
                            _stmt_stack[-1].append(value_2156)
                            value_2157 = _Cell(True)
                            _stmt_stack[-1].append(value_2157)
                            value_2158 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2158)
                            value_2159 = _Cell(value_2158)
                            _stmt_stack[-1].append(value_2159)
                            value_2160 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2160)
                            value_2161 = _Cell(value_2160)
                            _stmt_stack[-1].append(value_2161)
                            def value_2162(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_26864___389a80e8d8(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2163 = capture0.get()
                                    value_2164 = _Cell(value_2163)
                                    value_2165 = capture1.get()
                                    value_2166 = _storage._copy_e18b50ad06c684(value_2165, True)
                                    value_2167 = _Cell(value_2166)
                                    return value_2162(value_2164, value_2167)
                                return _Function(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_26864___389a80e8d8, invoke, clone, state._function_code(unit_408a44ecdc23.fn_chunk_react_virtual_mjs_t2p_call_26864___389a80e8d8), (state, capture0, capture1,))
                            value_2168 = _roots.keep(value_2162(value_2159, value_2161))
                            value_2169 = _Cell(value_2168)
                            _stmt_stack[-1].append(value_2169)
                            value_2170 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2153, value_2154, value_2155, value_2156, value_2157, value_2169)
                            _stmt_stack[-1].append(value_2170)
                            local_t2p_l3875_7d3782a292_2170 = value_2170
                            _roots.scopes[-1].append(local_t2p_l3875_7d3782a292_2170)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2172 = local_t2p_l3873_eddbc3eac8_2148
                            value_2173 = _Cell(value_2172)
                            _stmt_stack[-1].append(value_2173)
                            value_2174 = local_t2p_l3874_b49b831bde_2151
                            value_2175 = _Cell(value_2174)
                            _stmt_stack[-1].append(value_2175)
                            value_2176 = local_t2p_l3875_7d3782a292_2170
                            value_2177 = _Cell(value_2176)
                            _stmt_stack[-1].append(value_2177)
                            value_2178 = _Cell(True)
                            _stmt_stack[-1].append(value_2178)
                            value_2179 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2173, value_2175, value_2177, value_2178)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2180 = local_t2p_l3875_7d3782a292_2170
                        value_2181 = value_2180
                    value_2182 = _roots.keep(value_2181)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2183 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3876_9e67303504_2183 = value_2183
                        _roots.scopes[-1].append(local_t2p_l3876_9e67303504_2183)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2185 = "takeSnapshot"
                        value_2186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2185,))
                        local_t2p_l3877_898598f1f3_2186 = value_2186
                        _roots.scopes[-1].append(local_t2p_l3877_898598f1f3_2186)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2188 = _Cell("")
                            _stmt_stack[-1].append(value_2188)
                            value_2189 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2189)
                            value_2190 = _Cell("()=>{const snapshot=[];if(this.itemSizeCache.size===0)return snapshot;const m=this.getMeasurements();for(const item of m)if(item&&this.itemSizeCache.has(item.key))snapshot.push({index:item.index,key:item.key,start:item.start,size:item.size,end:item.end,lane:item.lane});return snapshot}")
                            _stmt_stack[-1].append(value_2190)
                            value_2191 = _Cell(False)
                            _stmt_stack[-1].append(value_2191)
                            value_2192 = _Cell(True)
                            _stmt_stack[-1].append(value_2192)
                            value_2193 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2193)
                            value_2194 = _Cell(value_2193)
                            _stmt_stack[-1].append(value_2194)
                            value_2195 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2195)
                            value_2196 = _Cell(value_2195)
                            _stmt_stack[-1].append(value_2196)
                            def value_2197(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2198 = capture0.get()
                                    value_2199 = _Cell(value_2198)
                                    value_2200 = capture1.get()
                                    value_2201 = _storage._copy_e18b50ad06c684(value_2200, True)
                                    value_2202 = _Cell(value_2201)
                                    return value_2197(value_2199, value_2202)
                                return _Function(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987, invoke, clone, state._function_code(unit_b7330de0a65b.fn_chunk_react_virtual_mjs_t2p_call_27592___a4bd322987), (state, capture0, capture1,))
                            value_2203 = _roots.keep(value_2197(value_2194, value_2196))
                            value_2204 = _Cell(value_2203)
                            _stmt_stack[-1].append(value_2204)
                            value_2205 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2188, value_2189, value_2190, value_2191, value_2192, value_2204)
                            _stmt_stack[-1].append(value_2205)
                            local_t2p_l3878_0b55a940d4_2205 = value_2205
                            _roots.scopes[-1].append(local_t2p_l3878_0b55a940d4_2205)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2207 = local_t2p_l3876_9e67303504_2183
                            value_2208 = _Cell(value_2207)
                            _stmt_stack[-1].append(value_2208)
                            value_2209 = local_t2p_l3877_898598f1f3_2186
                            value_2210 = _Cell(value_2209)
                            _stmt_stack[-1].append(value_2210)
                            value_2211 = local_t2p_l3878_0b55a940d4_2205
                            value_2212 = _Cell(value_2211)
                            _stmt_stack[-1].append(value_2212)
                            value_2213 = _Cell(True)
                            _stmt_stack[-1].append(value_2213)
                            value_2214 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2208, value_2210, value_2212, value_2213)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2215 = local_t2p_l3878_0b55a940d4_2205
                        value_2216 = value_2215
                    value_2217 = _roots.keep(value_2216)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2218 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3879_8f0a91fd1c_2218 = value_2218
                        _roots.scopes[-1].append(local_t2p_l3879_8f0a91fd1c_2218)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2220 = "_scrollToOffset"
                        value_2221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2220,))
                        local_t2p_l3880_8562d86ede_2221 = value_2221
                        _roots.scopes[-1].append(local_t2p_l3880_8562d86ede_2221)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2223 = _Cell("")
                            _stmt_stack[-1].append(value_2223)
                            value_2224 = _Cell(2.0)
                            _stmt_stack[-1].append(value_2224)
                            value_2225 = _Cell("(offset,{adjustments,behavior})=>{this._intendedScrollOffset=offset+(adjustments??0);this.options.scrollToFn(offset,{behavior,adjustments},this)}")
                            _stmt_stack[-1].append(value_2225)
                            value_2226 = _Cell(False)
                            _stmt_stack[-1].append(value_2226)
                            value_2227 = _Cell(True)
                            _stmt_stack[-1].append(value_2227)
                            value_2228 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2228)
                            value_2229 = _Cell(value_2228)
                            _stmt_stack[-1].append(value_2229)
                            value_2230 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2230)
                            value_2231 = _Cell(value_2230)
                            _stmt_stack[-1].append(value_2231)
                            def value_2232(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2233 = capture0.get()
                                    value_2234 = _Cell(value_2233)
                                    value_2235 = capture1.get()
                                    value_2236 = _storage._copy_e18b50ad06c684(value_2235, True)
                                    value_2237 = _Cell(value_2236)
                                    return value_2232(value_2234, value_2237)
                                return _Function(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15, invoke, clone, state._function_code(unit_4b904c3060f4.fn_chunk_react_virtual_mjs_t2p_call_27900___736174ab15), (state, capture0, capture1,))
                            value_2238 = _roots.keep(value_2232(value_2229, value_2231))
                            value_2239 = _Cell(value_2238)
                            _stmt_stack[-1].append(value_2239)
                            value_2240 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2223, value_2224, value_2225, value_2226, value_2227, value_2239)
                            _stmt_stack[-1].append(value_2240)
                            local_t2p_l3881_7c32a11c9d_2240 = value_2240
                            _roots.scopes[-1].append(local_t2p_l3881_7c32a11c9d_2240)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2242 = local_t2p_l3879_8f0a91fd1c_2218
                            value_2243 = _Cell(value_2242)
                            _stmt_stack[-1].append(value_2243)
                            value_2244 = local_t2p_l3880_8562d86ede_2221
                            value_2245 = _Cell(value_2244)
                            _stmt_stack[-1].append(value_2245)
                            value_2246 = local_t2p_l3881_7c32a11c9d_2240
                            value_2247 = _Cell(value_2246)
                            _stmt_stack[-1].append(value_2247)
                            value_2248 = _Cell(True)
                            _stmt_stack[-1].append(value_2248)
                            value_2249 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2243, value_2245, value_2247, value_2248)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2250 = local_t2p_l3881_7c32a11c9d_2240
                        value_2251 = value_2250
                    value_2252 = _roots.keep(value_2251)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2253 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3882_dec969d01c_2253 = value_2253
                        _roots.scopes[-1].append(local_t2p_l3882_dec969d01c_2253)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_2255 = "measure"
                        value_2256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2255,))
                        local_t2p_l3883_43b2620de2_2256 = value_2256
                        _roots.scopes[-1].append(local_t2p_l3883_43b2620de2_2256)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_2258 = _Cell("")
                            _stmt_stack[-1].append(value_2258)
                            value_2259 = _Cell(0.0)
                            _stmt_stack[-1].append(value_2259)
                            value_2260 = _Cell("()=>{this.pendingMin=null;this.itemSizeCache.clear();this.laneAssignments.clear();this.itemSizeCacheVersion++;this.notify(false)}")
                            _stmt_stack[-1].append(value_2260)
                            value_2261 = _Cell(False)
                            _stmt_stack[-1].append(value_2261)
                            value_2262 = _Cell(True)
                            _stmt_stack[-1].append(value_2262)
                            value_2263 = local_t2p_l3662_61f7a59b07_0.get()
                            _stmt_stack[-1].append(value_2263)
                            value_2264 = _Cell(value_2263)
                            _stmt_stack[-1].append(value_2264)
                            value_2265 = local_t2p_l3674_1a2dc82137_12.get()
                            _stmt_stack[-1].append(value_2265)
                            value_2266 = _Cell(value_2265)
                            _stmt_stack[-1].append(value_2266)
                            def value_2267(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_2268 = capture0.get()
                                    value_2269 = _Cell(value_2268)
                                    value_2270 = capture1.get()
                                    value_2271 = _storage._copy_e18b50ad06c684(value_2270, True)
                                    value_2272 = _Cell(value_2271)
                                    return value_2267(value_2269, value_2272)
                                return _Function(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1, invoke, clone, state._function_code(unit_e42c445a551a.fn_chunk_react_virtual_mjs_t2p_call_28059___643e6567d1), (state, capture0, capture1,))
                            value_2273 = _roots.keep(value_2267(value_2264, value_2266))
                            value_2274 = _Cell(value_2273)
                            _stmt_stack[-1].append(value_2274)
                            value_2275 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2258, value_2259, value_2260, value_2261, value_2262, value_2274)
                            _stmt_stack[-1].append(value_2275)
                            local_t2p_l3884_1986341455_2275 = value_2275
                            _roots.scopes[-1].append(local_t2p_l3884_1986341455_2275)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_2277 = local_t2p_l3882_dec969d01c_2253
                            value_2278 = _Cell(value_2277)
                            _stmt_stack[-1].append(value_2278)
                            value_2279 = local_t2p_l3883_43b2620de2_2256
                            value_2280 = _Cell(value_2279)
                            _stmt_stack[-1].append(value_2280)
                            value_2281 = local_t2p_l3884_1986341455_2275
                            value_2282 = _Cell(value_2281)
                            _stmt_stack[-1].append(value_2282)
                            value_2283 = _Cell(True)
                            _stmt_stack[-1].append(value_2283)
                            value_2284 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_2278, value_2280, value_2282, value_2283)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2285 = local_t2p_l3884_1986341455_2275
                        value_2286 = value_2285
                    value_2287 = _roots.keep(value_2286)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_2288 = local_t2p_l3674_1a2dc82137_12.get()
                        local_t2p_l3885_435185c1ee_2288 = value_2288
                        _roots.scopes[-1].append(local_t2p_l3885_435185c1ee_2288)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_2290 = local_t2p_l3885_435185c1ee_2288
                        value_2291 = _Cell(value_2290)
                        _stmt_stack[-1].append(value_2291)
                        value_2292 = "setOptions"
                        value_2293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2292,))
                        _stmt_stack[-1].append(value_2293)
                        value_2294 = _Cell(value_2293)
                        _stmt_stack[-1].append(value_2294)
                        value_2295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_2291, value_2294)
                        _stmt_stack[-1].append(value_2295)
                        local_t2p_l3886_9218b70aac_2295 = value_2295
                        _roots.scopes[-1].append(local_t2p_l3886_9218b70aac_2295)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_2297 = local_t2p_l3885_435185c1ee_2288
                        value_2298 = _Cell(value_2297)
                        _stmt_stack[-1].append(value_2298)
                        value_2299 = local_t2p_l3886_9218b70aac_2295
                        value_2300 = _Cell(value_2299)
                        _stmt_stack[-1].append(value_2300)
                        value_2301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_2298, value_2300)
                        _stmt_stack[-1].append(value_2301)
                        local_t2p_l3887_4b392d64ea_2301 = value_2301
                        _roots.scopes[-1].append(local_t2p_l3887_4b392d64ea_2301)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_2303 = local_t2p_l3887_4b392d64ea_2301
                    value_2304 = _Cell(value_2303)
                    _stmt_stack[-1].append(value_2304)
                    value_2305 = local_t2p_l3885_435185c1ee_2288
                    value_2306 = _Cell(value_2305)
                    _stmt_stack[-1].append(value_2306)
                    value_2307 = local_t2p_l3886_9218b70aac_2295
                    value_2308 = _Cell(value_2307)
                    _stmt_stack[-1].append(value_2308)
                    with _roots.heap.scope_context:
                        try:
                            value_2309 = local_t2p_l3675_fade0ef370_13.get()
                            value_2310 = _Cell(value_2309)
                            value_2311 = _Vector([value_2310], 1)
                            local_t2p_l3888_ae2169f0e5_2311 = _roots.bind(_Cell(value_2311))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_2313 = _roots.keep(local_t2p_l3888_ae2169f0e5_2311)
                        value_2314 = value_2313
                    value_2315 = _Cell(value_2314)
                    _stmt_stack[-1].append(value_2315)
                    value_2316 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_2304, value_2306, value_2308, value_2315)
                    _stmt_stack[-1].append(value_2316)
                    value_2317 = value_2316
            except (_Return, _Thrown) as _stmt_error:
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
                value_2318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_2318)
                return value_2318
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0 = False
def fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0(state, local_t2p_l3948_6ebfd61db1_0, local_t2p_l3949_d2d2cf3860_1, local_t2p_l3950_97c0fce270_2, local_t2p_l3951_5c02dfc732_3, local_t2p_l3952_1bfecdb59d_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0"
    global _linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0, unit_9e9201baafa1
    if not _linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0:
        from harness._translated.units.apps.web.bootstrap.chunk_react_virtual_5c519111aa.functions import part_7 as unit_9e9201baafa1
        _linked_fn_chunk_react_virtual_mjs_t2p_call_31970___301b9745c0 = True
    with state._heap.frame(state, (local_t2p_l3948_6ebfd61db1_0, local_t2p_l3949_d2d2cf3860_1, local_t2p_l3950_97c0fce270_2, local_t2p_l3951_5c02dfc732_3, local_t2p_l3952_1bfecdb59d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3948_6ebfd61db1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3952_1bfecdb59d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3949_d2d2cf3860_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3950_97c0fce270_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_9e9201baafa1.fn_chunk_react_virtual_mjs_t2p_fn_31970____aff94962c9(state, value_7, value_9, value_11, value_13)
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

_linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e = False
def fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e(state, local_t2p_l3971_c2edeb8537_0, local_t2p_l3972_7f885f5225_1, local_t2p_l3973_1c11759685_2, local_t2p_l3974_feccb46f36_3):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e"
    global _linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e, unit_a28d0c353178
    if not _linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e = True
    with state._heap.frame(state, (local_t2p_l3971_c2edeb8537_0, local_t2p_l3972_7f885f5225_1, local_t2p_l3973_1c11759685_2, local_t2p_l3974_feccb46f36_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3971_c2edeb8537_0.get()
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

def fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e(state, local_t2p_l3975_583f97c7e8_0, local_t2p_l3976_eb1f63db46_1, local_t2p_l3977_61a4bd5ac0_2, local_t2p_l3978_27a17abb03_3, local_t2p_l3979_09aa3d56b4_4):
    "Generated function: fn_chunk_react_virtual_mjs_t2p_call_32071___60f5ac9e7e"
    with state._heap.frame(state, (local_t2p_l3975_583f97c7e8_0, local_t2p_l3976_eb1f63db46_1, local_t2p_l3977_61a4bd5ac0_2, local_t2p_l3978_27a17abb03_3, local_t2p_l3979_09aa3d56b4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3975_583f97c7e8_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3979_09aa3d56b4_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3976_eb1f63db46_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3977_61a4bd5ac0_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = fn_chunk_react_virtual_mjs_t2p_fn_32071____103b3e1e9e(state, value_7, value_9, value_11, value_13)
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
